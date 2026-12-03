"""Basic unit tests for ``lklcom.jfactor`` and ``lklcom.reader``."""

import tracemalloc

import numpy as np
import pytest
import tables

import lklcom


def test_builtin_and_custom_jfactors(mock_lklcom_h5):
    """Verify GeringerSameth, Bonnivard, and Custom J-factor initialization."""
    geringer = lklcom.jfactor.GeringerSameth(
        channel="bb",
        sources=["Segue1", "Draco"],
        collaborations={"IACT": 2.6},
        combination_data=mock_lklcom_h5,
    )
    assert geringer.get_logJ() == {"Segue1": {"IACT": pytest.approx(19.36)}}
    assert geringer.get_DlogJ() == {"Segue1": {"IACT": pytest.approx(0.35)}}

    bonnivard = lklcom.jfactor.Bonnivard(
        channel="mumu",
        sources=["UrsaMajorII"],
        collaborations={"IACT": 0.1},
        precision=4,
    )
    assert bonnivard.get_logJ()["UrsaMajorII"]["IACT"] == pytest.approx(18.9449)
    assert bonnivard.get_DlogJ()["UrsaMajorII"]["IACT"] == pytest.approx(0.4038)

    custom = lklcom.jfactor.Custom(
        logJ={"Segue1": {"IACT": 19.25}},
        DlogJ={"Segue1": {"IACT": 0.25}},
        channel="bb",
    )
    assert custom.get_logJ()["Segue1"]["IACT"] == pytest.approx(19.25)
    assert custom.get_DlogJ_comb()["Segue1"]["IACT"] == pytest.approx(0.25)


def test_readers_hdf5_txtdir_and_custom(tmp_path, mock_lklcom_h5):
    """Verify reading tables with LklCom_hdf5, LklCom_txtdir, and LklCom_custom."""
    jfactor_h5 = lklcom.jfactor.GeringerSameth(
        channel="bb",
        sources=["Segue1", "UrsaMajorII"],
        collaborations={"IACT": 2.6},
        combination_data=mock_lklcom_h5,
    )
    hdf5_reader = lklcom.reader.LklCom_hdf5(LklCom_jfactor_class=jfactor_h5)
    tracemalloc.start()
    try:
        data = hdf5_reader(simulation=0)
        _, reader_peak = tracemalloc.get_traced_memory()
    finally:
        tracemalloc.stop()
    assert reader_peak < 128 * 1024 * 1024
    simu1 = hdf5_reader(simulation=1)
    assert len(tables.file._open_files) == 0

    for source in ("Segue1", "UrsaMajorII"):
        assert data[source]["IACT"]["masses"].shape == (2,)
        assert data[source]["IACT"]["sigmav_range"].shape == (51,)
        assert data[source]["IACT"]["ts_values"].shape == (2, 51)
        assert simu1[source]["IACT"]["ts_values"].shape == (2, 51)

    txt_dir = tmp_path / "glike_txt"
    txt_dir.mkdir()
    tracemalloc.start()
    try:
        lklcom.io.lklcom_to_gLike(mock_lklcom_h5, str(txt_dir), reduce=False)
        _, export_peak = tracemalloc.get_traced_memory()
    finally:
        tracemalloc.stop()
    assert export_peak < 128 * 1024 * 1024
    assert len(tables.file._open_files) == 0

    jfactor_txt = lklcom.jfactor.GeringerSameth(
        channel="bb",
        sources=["Segue1", "UrsaMajorII"],
        collaborations={"IACT": 2.6},
        combination_data=str(txt_dir),
    )
    txt_reader = lklcom.reader.LklCom_txtdir(LklCom_jfactor_class=jfactor_txt)
    txt_data = txt_reader(simulation=0)

    for source in ("Segue1", "UrsaMajorII"):
        assert np.allclose(
            txt_data[source]["IACT"]["masses"], data[source]["IACT"]["masses"]
        )
        assert np.allclose(
            txt_data[source]["IACT"]["ts_values"], data[source]["IACT"]["ts_values"]
        )

    custom_reader = lklcom.reader.LklCom_custom(
        LklCom_jfactor_class=jfactor_h5,
        channel="bb",
        combination_data={0: data},
        simulations=[0],
    )
    assert set(custom_reader(simulation=0)) == {"Segue1", "UrsaMajorII"}

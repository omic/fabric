"""Stores made before the rename to fabricdb (`.attest`) keep their claims and sidecars."""
import os

from fabricdb import FabricDB
from fabricdb.infrastructure.fabric_db import migrate_store_suffix


def _store_with_one_claim(path):
    db = FabricDB(path, embedding_dim=None)
    db.ingest(subject=("a", "gene"), predicate=("relates_to", "relates_to"), object=("b", "gene"),
              provenance={"source_type": "observation", "source_id": "t"})
    return db


def test_a_migrated_store_opened_by_its_old_name_keeps_its_sidecars(tmp_path):
    old = str(tmp_path / "s.attest")
    _store_with_one_claim(old).close()
    assert os.path.exists(old + ".chain.json")
    migrate_store_suffix(old)
    db = FabricDB(old, embedding_dim=None)
    assert db._chain_log_path() == str(tmp_path / "s.fab.chain.json")
    assert os.path.exists(db._chain_log_path())
    assert db.count_claims() == 1
    db.close()


def test_an_attest_snapshot_restored_to_a_fab_path_keeps_its_claims(tmp_path):
    db = _store_with_one_claim(str(tmp_path / "old.attest"))
    db.snapshot(str(tmp_path / "snap"))
    db.close()
    restored = FabricDB.restore(str(tmp_path / "snap"), str(tmp_path / "y.fab"), embedding_dim=None)
    assert restored.count_claims() == 1
    restored.close()
    restored_files = sorted(name for name in os.listdir(tmp_path) if name.startswith("y."))
    assert restored_files[:2] == ["y.attest", "y.attest.chain.json"]
    assert not any(name.startswith("y.fab") for name in restored_files)

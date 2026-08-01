from datetime import datetime, timedelta, timezone

from Core.file_write_payload import FileWritePayloadService


def test_payload_reference_contains_digest_and_size_but_not_text() -> None:
    service = FileWritePayloadService()
    reference = service.stage(
        target_path="/Users/test/note.txt",
        owner_id="owner-1",
        text="titkos tartalom",
    )

    assert reference.byte_count == len("titkos tartalom".encode("utf-8"))
    assert "titkos" not in repr(reference)
    assert len(reference.sha256) == 64


def test_payload_is_owner_target_evidence_bound_and_one_use() -> None:
    service = FileWritePayloadService()
    reference = service.stage(target_path="/target", owner_id="owner", text="hello")

    for changed in (
        {"owner_id": "other"},
        {"target_path": "/other"},
        {"expected_sha256": "0" * 64},
        {"expected_byte_count": 99},
    ):
        arguments = {
            "owner_id": "owner",
            "target_path": "/target",
            "expected_sha256": reference.sha256,
            "expected_byte_count": reference.byte_count,
        }
        arguments.update(changed)
        try:
            service.consume(reference.id, **arguments)
        except ValueError:
            pass
        else:
            raise AssertionError("Payload accepted mismatched binding evidence.")

    assert service.consume(
        reference.id,
        owner_id="owner",
        target_path="/target",
        expected_sha256=reference.sha256,
        expected_byte_count=reference.byte_count,
    ) == "hello"
    try:
        service.consume(
            reference.id,
            owner_id="owner",
            target_path="/target",
            expected_sha256=reference.sha256,
            expected_byte_count=reference.byte_count,
        )
    except ValueError as error:
        assert "already consumed" in str(error)
    else:
        raise AssertionError("Payload was reusable.")


def test_expired_and_oversized_payloads_are_rejected() -> None:
    now = datetime.now(timezone.utc)
    service = FileWritePayloadService(ttl=timedelta(seconds=1), max_bytes=4)
    reference = service.stage(target_path="/target", owner_id="owner", text="1234", now=now)

    try:
        service.consume(
            reference.id,
            owner_id="owner",
            target_path="/target",
            expected_sha256=reference.sha256,
            expected_byte_count=reference.byte_count,
            now=now + timedelta(seconds=1),
        )
    except ValueError as error:
        assert "expired" in str(error)
    else:
        raise AssertionError("Expired payload was accepted.")

    try:
        service.stage(target_path="/target", owner_id="owner", text="12345")
    except ValueError as error:
        assert "byte limit" in str(error)
    else:
        raise AssertionError("Oversized payload was accepted.")

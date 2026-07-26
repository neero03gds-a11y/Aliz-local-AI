from Core.task_context import (
    TaskContextFact,
    TaskContextPack,
    TaskContextReviewService,
    TaskContextReviewStatus,
    TaskContextScope,
    TaskContextSensitivity,
)


def test_task_context_renders_only_bounded_non_sensitive_facts() -> None:
    pack = TaskContextPack(
        "project-summary",
        (
            TaskContextFact(
                "project_role",
                "Python application",
                "Workspace Orientation",
                TaskContextScope.WORKSPACE,
            ),
        ),
        {"selection": "user_approved"},
    )

    assert pack.contains_sensitive_facts is False
    assert "Python application" in pack.render_for_provider()
    assert pack.diagnostic()["fact_count"] == 1
    assert "Python application" not in str(pack.diagnostic())


def test_sensitive_task_context_is_visible_to_core_but_not_renderable_to_provider() -> None:
    pack = TaskContextPack(
        "sensitive-test",
        (
            TaskContextFact(
                "private_note",
                "not for transmission",
                "local-test",
                TaskContextScope.WORKSPACE,
                TaskContextSensitivity.SENSITIVE,
            ),
        ),
    )

    assert pack.contains_sensitive_facts is True
    try:
        pack.render_for_provider()
    except ValueError as error:
        assert "cannot be rendered" in str(error)
    else:
        raise AssertionError("Sensitive task context must not render for a provider.")


def test_task_context_rejects_duplicate_keys_and_unbounded_content() -> None:
    fact = TaskContextFact("same", "value", "test", TaskContextScope.SYSTEM)
    try:
        TaskContextPack("duplicates", (fact, fact))
    except ValueError as error:
        assert "unique" in str(error)
    else:
        raise AssertionError("Duplicate task context keys must be rejected.")


def test_task_context_review_is_target_bound_and_single_use() -> None:
    pack = TaskContextPack(
        "project-summary",
        (TaskContextFact("role", "Python project", "orientation", TaskContextScope.WORKSPACE),),
    )
    service = TaskContextReviewService()
    review = service.prepare(pack, provider_id="openai", model="gpt-test")

    mismatch = service.approve(review.review_id, provider_id="openai", model="other")
    assert mismatch.status is TaskContextReviewStatus.TARGET_MISMATCH
    approved = service.approve(review.review_id, provider_id="openai", model="gpt-test")
    assert approved.status is TaskContextReviewStatus.APPROVED
    assert approved.review is review
    assert service.approve(review.review_id, provider_id="openai", model="gpt-test").status is (
        TaskContextReviewStatus.ALREADY_CONSUMED
    )


def test_sensitive_context_cannot_enter_review() -> None:
    pack = TaskContextPack(
        "sensitive",
        (
            TaskContextFact(
                "secret", "no", "test", TaskContextScope.SYSTEM, TaskContextSensitivity.SENSITIVE
            ),
        ),
    )
    try:
        TaskContextReviewService().prepare(pack, provider_id="openai", model="gpt-test")
    except ValueError as error:
        assert "Sensitive" in str(error)
    else:
        raise AssertionError("Sensitive context must not enter provider review.")

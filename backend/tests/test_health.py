from alkhedma_backend import create_app


def test_health_endpoint_returns_safe_success_response():
    app = create_app()
    response = app.test_client().get("/health", headers={"X-Request-ID": "smoke-test-1"})

    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}
    assert response.headers["X-Request-ID"] == "smoke-test-1"

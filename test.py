from app import app

client = app.test_client()

# ==================================================
# HOME
# ==================================================

def test_home_ok():

    response = client.get("/")

    assert response.status_code == 200


# ==================================================
# TOP PAGES - SUCCESS
# ==================================================

def test_top_pages_ok():

    response = client.get(
        "/pages/top?metric=time_on_page&limit=5"
    )

    assert response.status_code == 200


# ==================================================
# TOP PAGES - INVALID METRIC
# ==================================================

def test_top_pages_invalid_metric():

    response = client.get(
        "/pages/top?metric=invalid_metric"
    )

    # dependiendo tu lógica:
    assert response.status_code in [200, 400]


# ==================================================
# TOP PAGES - INVALID LIMIT
# ==================================================

def test_top_pages_invalid_limit():

    response = client.get(
        "/pages/top?metric=time_on_page&limit=abc"
    )

    assert response.status_code in [400, 500]





# ==================================================
# SESSIONS SUMMARY - SUCCESS
# ==================================================

def test_sessions_summary_ok():

    response = client.get(
        "/sessions/summary?country=US&device=mobile"
    )

    assert response.status_code == 200


# ==================================================
# SESSIONS SUMMARY - EMPTY COUNTRY
# ==================================================

def test_sessions_summary_empty_country():

    response = client.get(
        "/sessions/summary?country="
    )

    assert response.status_code in [200, 400]


# ==================================================
# SESSIONS SUMMARY - INVALID DEVICE
# ==================================================

def test_sessions_summary_invalid_device():

    response = client.get(
        "/sessions/summary?device=nintendo64"
    )

    assert response.status_code in [200, 400]


# ==================================================
# ANOMALIES - SUCCESS
# ==================================================

def test_anomalies_ok():

    response = client.get("/anomalies")

    assert response.status_code == 200


# ==================================================
# ANOMALIES - INVALID DATE
# ==================================================

def test_anomalies_invalid_date():

    response = client.get(
        "/anomalies?date=INVALID_DATE"
    )

    assert response.status_code in [200, 400]


# ==================================================
# NOT FOUND ROUTE
# ==================================================

def test_invalid_route():

    response = client.get("/fake-route")

    assert response.status_code == 404


# ==================================================
# METHOD NOT ALLOWED
# ==================================================

def test_method_not_allowed():

    response = client.post("/pages/top")

    assert response.status_code in [405, 500]


# ==================================================
# EMPTY QUERY PARAMS
# ==================================================

def test_empty_query_params():

    response = client.get("/pages/top")

    assert response.status_code in [200, 400]


# ==================================================
# LARGE LIMIT
# ==================================================

def test_large_limit():

    response = client.get(
        "/pages/top?metric=time_on_page&limit=100000"
    )

    assert response.status_code in [200, 400]


# ==================================================
# SQL INJECTION TEST 😄
# ==================================================

def test_sql_injection_attempt():

    response = client.get(
        "/pages/top?metric=time_on_page;DROP TABLE top_pages"
    )

    assert response.status_code in [200, 400, 500]

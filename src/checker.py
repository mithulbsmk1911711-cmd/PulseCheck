
import requests
import time

from src.models import CheckResult


def check_api(name, url):

    start_time = time.perf_counter()

    try:
        response = requests.get(url, timeout=10)

        response_time = time.perf_counter() - start_time

        response.raise_for_status()

        return CheckResult(
            name=name,
            url=url,
            status_code=response.status_code,
            response_time=round(response_time, 3),
            success=True
        )

    except requests.exceptions.HTTPError as error:

        return CheckResult(
            name=name,
            url=url,
            status_code=error.response.status_code,
            response_time=round(time.perf_counter() - start_time, 3),
            success=False,
            error=f"HTTP Error: {error}"
        )

    except requests.exceptions.Timeout:

        return CheckResult(
            name=name,
            url=url,
            status_code=0,
            response_time=round(time.perf_counter() - start_time, 3),
            success=False,
            error="Request timed out"
        )

    except requests.exceptions.ConnectionError:

        return CheckResult(
            name=name,
            url=url,
            status_code=0,
            response_time=round(time.perf_counter() - start_time, 3),
            success=False,
            error="Connection failed"
        )

    except requests.exceptions.RequestException as error:

        return CheckResult(
            name=name,
            url=url,
            status_code=0,
            response_time=round(time.perf_counter() - start_time, 3),
            success=False,
            error=str(error)
        )

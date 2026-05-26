import time
import httpx


class ServerestUserFixture:
    API_BASE_URL = "https://serverest.dev"
    PASSWORD = "Teste@123"

    @classmethod
    def create_admin_user(cls):
        email = f"ita.{int(time.time() * 1000)}@test.com"

        payload = {
            "nome": "ITA Test User",
            "email": email,
            "password": cls.PASSWORD,
            "administrador": "true"
        }

        response = httpx.post(
            f"{cls.API_BASE_URL}/usuarios",
            json=payload,
            timeout=30
        )

        response.raise_for_status()

        return {
            "email": email,
            "password": cls.PASSWORD,
            "id": response.json().get("_id")
        }
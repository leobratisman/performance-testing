from locust import task, User, between

from tests.perf.clients.http.gateway.locust import GatewayHTTPTaskSet
from tests.perf.clients.http.gateway.users.schema import CreateUserResponseSchema
from tests.perf.tools.locust.user import LocustBaseUser


class GetAccountsTaskSet(GatewayHTTPTaskSet):
    create_user_response: CreateUserResponseSchema | None = None

    @task(2)
    def create_user(self):
        self.create_user_response = self.users_gateway_client.create_user()

    @task(2)
    def open_deposit_account(self):
        if not self.create_user_response:
            return
        
        self.accounts_gateway_client.open_deposit_account(user_id=self.create_user_response.user.id)

    @task(6)
    def get_accounts(self):
        if not self.create_user_response:
            return
        
        self.accounts_gateway_client.get_accounts(user_id=self.create_user_response.user.id)


class GetAccountsScenarioUser(LocustBaseUser):
    tasks = [GetAccountsTaskSet]

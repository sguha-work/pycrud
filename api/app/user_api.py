
from app.schemas import CreateUserRequest, CreateUserResponse, GetUsersResponse, GetUsersByNameResponse
from app.db import DbSession
from sqlalchemy import text
def user_api(app):
    @app.post(
        '/user',
        response_model = CreateUserResponse    
    )
    def create_user(payload: CreateUserRequest):

        pass
    pass

    @app.get(
        '/user',
        response_model = GetUsersResponse
    )
    def get_users(db: DbSession):
        rows = db.execute(text('SELECT * FROM pycrud.userdata')).mappings().all()
        return {"status": 200, "data": rows} 
    
    @app.get(
            '/user/name/{name}',
            response_model = GetUsersByNameResponse
    )
    def get_user_by_name(name: str, db: DbSession):
        rows = db.execute(text('SELECT * FROM pycrud.userdata WHERE name = :name'),{"name": name},).mappings().all()
        return {"status": 200, "data": rows} 
        

from app.schemas import CreateUserRequest, CreateUserResponse, GetUsersResponse, GetUsersByNameResponse, GetUserByIdResponse, DeleteUserByIdResponse, UpdateUserRequest, UpdateUserResponse  # Import request and response types used by the API routes.
from app.db import DbSession  # Import the database session type for dependency injection.
from fastapi import HTTPException, status  # Import FastAPI exception and HTTP status utilities.
from sqlalchemy import text  # Import SQLAlchemy text for parameterized SQL statements.

def user_api(app):
    # Register all user CRUD routes on the supplied FastAPI application.
    @app.post(
        '/user',  # Define the endpoint path for creating a user.
        response_model = CreateUserResponse  # Validate and shape the create-user response.
    )
    def create_user(payload: CreateUserRequest, db: DbSession):
        # Create a user record from the request payload.
        try:
            # Execute the insert and retrieve the newly created row.
            row = (
            db.execute(
                text("""
                    INSERT INTO pycrud.userdata (name, address)
                    VALUES (:name, :address)
                    RETURNING id, name, address
                """),
                {"name": payload.name, "address": payload.address},  # Map SQL parameters to payload fields.
                )
                .mappings()  # Convert the database row to a mapping.
                .first()  # Return only the first inserted row.
            )
            db.commit()  # Persist the successful insert transaction.
            return {"status": 201, "data": row}  # Return the created record with a 201 status.
        except Exception as e:
            # Roll back the transaction and report a server error if creation fails.
            db.rollback()  # Discard the failed transaction's database changes.
            raise HTTPException(
                status_code=500,  # Indicate an internal server error.
                detail=f"error occurred: {str(e)}"  # Include the underlying error message in the response.
            )
        
    @app.get(
        '/user',  # Define the endpoint path for listing users.
        response_model = GetUsersResponse  # Validate and shape the get-users response.
    )
    def get_users(db: DbSession):
        # Retrieve all user records.
        try:
            rows = db.execute(text('SELECT * FROM pycrud.userdata')).mappings().all()  # Execute the select query and return every mapped row.
            return {"status": 200, "data": rows}  # Return the retrieved users with a successful status.
        except Exception as e:
            # Report a server error if the user list cannot be retrieved.
            raise HTTPException(
                status_code=500,  # Indicate an internal server error.
                detail=f"error occurred: {str(e)}"  # Include the underlying error message in the response.
            )
    
    @app.get(
            '/user/name/{name}',  # Define the endpoint path for searching users by name.
            response_model = GetUsersByNameResponse  # Validate and shape the name-search response.
    )
    def get_user_by_name(name: str, db: DbSession):
        # Find users whose names match the supplied name, case-insensitively.
        try :
            rows = db.execute(text('SELECT * FROM pycrud.userdata WHERE name ILIKE :name'),{"name": name.lower()},).mappings().all()  # Lowercase the search value and return all matching rows.
            return {"status": 200, "data": rows}  # Return matching users with a successful status.
        except Exception as e:
            # Report a server error if the name search fails.
            raise HTTPException(
                status_code=500,  # Indicate an internal server error.
                detail=f"error occurred: {str(e)}"  # Include the underlying error message in the response.
            )
    
    @app.get(
                '/user/id/{id}',  # Define the endpoint path for retrieving a user by ID.
                response_model = GetUserByIdResponse  # Validate and shape the ID lookup response.
        )
    def get_user_by_id(id: int, db: DbSession):
        # Retrieve the user record matching the supplied numeric ID.
        try :
            rows = db.execute(text('SELECT * FROM pycrud.userdata WHERE id = :id'),{"id": id},).mappings().first()  # Execute the parameterized lookup and return the first matching row.
            if not rows:
                return {"status": 200, "data": None}  # Return a successful response with no data when the ID is absent.
            return {"status": 200, "data": rows}  # Return the found user with a successful status.
        except Exception as e:
            # Report a server error if the ID lookup fails.
            raise HTTPException(
                status_code=500,  # Indicate an internal server error.
                detail=f"error occurred: {str(e)}"  # Include the underlying error message in the response.
            )
    
    @app.delete(
            '/user/id/{id}',  # Define the endpoint path for deleting a user by ID.
            response_model = DeleteUserByIdResponse  # Validate and shape the delete response.
    )
    def delete_user_by_id(id: int, db: DbSession):
        # Delete the user record matching the supplied numeric ID.
        try :
            # Execute the delete and capture the removed row.
            deleted_row = (
                db.execute(
                    text("""
                        DELETE FROM pycrud.userdata
                        WHERE id = :id
                        RETURNING id, name, address
                    """),
                    {"id": id},  # Bind the route ID to the SQL parameter.
                )
                .mappings()  # Convert the deleted row to a mapping.
                .first()  # Return only the first deleted row.
            )
            db.commit()  # Persist the delete transaction.

            if not deleted_row:
                # Return a 404 response when no row matched the requested ID.
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,  # Indicate that the requested user does not exist.
                    detail=f"User with id {id} not found",  # Identify the missing user in the error response.
                )

            return {"status": 200, "data": deleted_row}  # Return the deleted record with a successful status.
        except Exception as e:
            # Roll back the transaction and report a server error if deletion fails.
            db.rollback()  # Discard the failed transaction's database changes.
            raise HTTPException(
                status_code=500,  # Indicate an internal server error.
                detail=f"error occurred: {str(e)}"  # Include the underlying error message in the response.
            )

    @app.patch(
            '/user/id/{id}',
            response_model=UpdateUserResponse
    )
    def update_user_by_id(id: int, payload: UpdateUserRequest, db: DbSession):
        # Update only the name and/or address fields that are included in the PATCH request.
        try:
            updates = payload.model_dump(exclude_unset=True)
            if not updates:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="At least one field (name or address) must be provided",
                )

            set_clauses = []
            parameters = {"id": id}
            if "name" in updates:
                set_clauses.append("name = :name")
                parameters["name"] = updates["name"]
            if "address" in updates:
                set_clauses.append("address = :address")
                parameters["address"] = updates["address"]

            updated_row = (
                db.execute(
                    text(
                        "UPDATE pycrud.userdata "
                        "SET " + ", ".join(set_clauses) + " "
                        "WHERE id = :id "
                        "RETURNING id, name, address"
                    ),
                    parameters,
                )
                .mappings()
                .first()
            )

            if not updated_row:
                db.rollback()
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail=f"User with id {id} not found",
                )

            db.commit()
            return {"status": 200, "data": updated_row}
        except HTTPException:
            raise
        except Exception as e:
            db.rollback()
            raise HTTPException(
                status_code=500,
                detail=f"error occurred: {str(e)}"
            )
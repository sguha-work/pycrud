"""Pydantic schemas (request and response models) for the Greeting API."""  # Module docstring describing the file's purpose.

from pydantic import BaseModel, Field  # BaseModel provides validation/serialization; Field adds constraints and metadata.


class GreetingRequest(BaseModel):  # Defines the JSON structure the client must send in the request body.
    """Request body containing the name of the person to greet."""  # Class docstring describing the model.

    name: str = Field(  # Declares a required string field called "name".
        ...,  # The ellipsis marks this field as required (no default value).
        min_length=1,  # Rejects empty strings so a greeting always has a name.
        max_length=100,  # Caps the length to protect against excessively large inputs.
        description="Name of the person to greet.",  # Description shown in the generated OpenAPI docs.
        examples=["Guha"],  # Example value shown in the generated OpenAPI docs.
    )  # Closes the Field(...) definition.


class GreetingResponse(BaseModel):  # Defines the JSON structure returned to the client.
    """Response body containing the generated greeting message."""  # Class docstring describing the model.

    message: str = Field(  # Declares a string field called "message".
        ...,  # The ellipsis marks this field as always present in the response.
        description="Greeting message generated for the supplied name.",  # Description shown in the OpenAPI docs.
        examples=["Hello Guha"],  # Example value shown in the OpenAPI docs.
    )  # Closes the Field(...) definition.

class UserData(BaseModel):
    id: int = Field(..., examples=[1])
    name: str = Field(..., examples=["guha"])
    address: str = Field(..., examples=["hyd"])
class CreateUserRequest(BaseModel):
    name: str = Field(
        min_length = 1,
        max_length = 100
    )
    address: str = Field(
        min_length = 5,
        max_length = 100
    )
class CreateUserResponse(BaseModel):
    status: int = Field(..., examples=[200])
    data: UserData

class GetUsersResponse(BaseModel):
    status: int = Field(..., examples=[200])
    data: list[UserData] = Field(default_factory=list)
class GetUsersByNameResponse(BaseModel):
    status: int = Field(..., examples=[200])
    data: list[UserData] = Field(default_factory=list)
class GetUserByIdResponse(BaseModel):
    status: int = Field(..., examples=[200])
    data: UserData|None
class DeleteUserByIdResponse(BaseModel):
    status: int = Field(..., examples=[200])
    data: UserData

class UpdateUserRequest(BaseModel):
    name: str | None = Field(
        default=None,
        min_length=1,
        max_length=100
    )
    address: str | None = Field(
        default=None,
        min_length=5,
        max_length=100
    )

class UpdateUserResponse(BaseModel):
    status: int = Field(..., examples=[200])
    data: UserData
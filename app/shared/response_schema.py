from typing import Any, Generic, Optional, TypeVar

from pydantic import BaseModel

T = TypeVar("T")


class ApiResponse(BaseModel, Generic[T]):
    success: bool
    status_code: int
    message: str
    data: Optional[T] = None
    errors: Optional[Any] = None

    @classmethod
    def ok(
        cls, data: T = None, message: str = "Operación exitosa", status_code: int = 200
    ):
        return cls(
            success=True,
            status_code=status_code,
            message=message,
            data=data,
            errors=None,
        )

    @classmethod
    def fail(
        cls,
        message: str = "Error en la operación",
        status_code: int = 400,
        errors: Any = None,
    ):
        return cls(
            success=False,
            status_code=status_code,
            message=message,
            data=None,
            errors=errors,
        )

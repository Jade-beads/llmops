"""Common exception package."""
from .exception import CustomException, ForbiddenException, FailException, NotFoundException, UnauthorizedException, \
    ValidateErrorException

__all__ = ["CustomException", "ForbiddenException", "FailException", "NotFoundException", "UnauthorizedException",
           "ValidateErrorException"]

from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request
from starlette.responses import Response

from app.api.health import router as health_router
from app.core.config import Settings, get_settings
from app.core.csp import FONT_SRC_CSP
from app.core.errors import (
    AppError,
    app_error_to_response,
    authentication_error,
    authorization_error,
    processing_error,
    validation_error,
)
from accounts.router import create_account_router
from accounts.service import AccountAdminService
from app.persistence import SQLiteDatabase, SQLiteRepository
from app.retrieval import ChromaVectorStore
from app.core.responses import success_response
from auth.jwt import JWTService
from auth.authz.router import create_authorization_router
from auth.router import create_auth_router
from auth.service import AuthenticationService
from audit.router import create_audit_router
from audit.service import AuditService
from feedback.evaluation import HeuristicSelfEvaluator
from feedback.history import ChatHistoryService
from feedback.issues import NewIssueService
from feedback.issues_router import create_issues_router
from feedback.router import create_feedback_router
from feedback.service import FeedbackService
from files.management import FileManagementService
from files.router import create_files_router
from files.pipeline import ProcessingService
from files.service import FileUploadService
from retention.router import create_retention_router
from retention.service import RetentionService
from search.answer import AnswerAssemblyService
from search.retrieval import RetrievalService
from search.router import create_search_router
from search.service import ConsultationService
from llm.connection import LLMConnectionService
from llm.router import create_llm_blocking_router, create_llm_router
from llm.service import LLMConfigService
from mail.router import create_mail_router
from mail.service import MailService
from settings.router import create_personal_settings_router
from settings.service import PersonalSettingsService


class FontSrcCspMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next) -> Response:
        response = await call_next(request)
        response.headers["Content-Security-Policy"] = FONT_SRC_CSP
        return response


def create_app(
    settings: Settings | None = None,
    auth_service: AuthenticationService | None = None,
    audit_service: AuditService | None = None,
    mail_service: MailService | None = None,
    llm_service: LLMConfigService | None = None,
    llm_connection_service: LLMConnectionService | None = None,
    personal_settings_service: PersonalSettingsService | None = None,
    account_service: AccountAdminService | None = None,
    file_service: FileUploadService | None = None,
    processing_service: ProcessingService | None = None,
    management_service: FileManagementService | None = None,
    consultation_service: ConsultationService | None = None,
    retrieval_service: RetrievalService | None = None,
    answer_service: AnswerAssemblyService | None = None,
    retention_service: RetentionService | None = None,
    feedback_service: FeedbackService | None = None,
    history_service: ChatHistoryService | None = None,
    issue_service: NewIssueService | None = None,
    vector_store: ChromaVectorStore | None = None,
) -> FastAPI:
    resolved_settings = settings or get_settings()
    app = FastAPI(title=resolved_settings.app_name)
    app.state.settings = resolved_settings
    app.add_middleware(FontSrcCspMiddleware)
    repository = SQLiteRepository(SQLiteDatabase(resolved_settings.database_path))
    resolved_auth_service = auth_service or AuthenticationService(
        repository,
        JWTService(resolved_settings.jwt_secret, resolved_settings.jwt_expiration_minutes),
    )
    resolved_audit_service = audit_service or AuditService(repository)
    resolved_mail_service = mail_service or MailService(repository, audit_service=resolved_audit_service)
    resolved_llm_service = llm_service or LLMConfigService(repository)
    resolved_llm_connection_service = llm_connection_service or LLMConnectionService(
        repository,
        resolved_llm_service,
    )
    resolved_personal_settings_service = personal_settings_service or PersonalSettingsService(repository)
    resolved_account_service = account_service or AccountAdminService(
        repository,
        audit_service=resolved_audit_service,
        mail_service=resolved_mail_service,
    )
    resolved_file_service = file_service or FileUploadService(
        repository,
        connection_service=resolved_llm_connection_service,
    )
    resolved_vector_store = vector_store or ChromaVectorStore()
    resolved_processing_service = processing_service or ProcessingService(
        repository,
        vector_store=resolved_vector_store,
        connection_service=resolved_llm_connection_service,
    )
    resolved_management_service = management_service or FileManagementService(
        repository,
        resolved_processing_service,
        audit_service=resolved_audit_service,
    )
    resolved_consultation_service = consultation_service or ConsultationService(
        connection_service=resolved_llm_connection_service,
    )
    resolved_retrieval_service = retrieval_service or RetrievalService(vector_store=resolved_vector_store)
    resolved_answer_service = answer_service or AnswerAssemblyService()
    resolved_retention_service = retention_service or RetentionService(repository, vector_store=resolved_vector_store)
    resolved_feedback_service = feedback_service or FeedbackService(
        repository,
        self_evaluator=HeuristicSelfEvaluator(),
    )
    resolved_history_service = history_service or ChatHistoryService(repository)
    resolved_issue_service = issue_service or NewIssueService(repository, vector_store=resolved_vector_store)
    app.state.auth_service = resolved_auth_service
    app.state.audit_service = resolved_audit_service
    app.state.mail_service = resolved_mail_service
    app.state.llm_service = resolved_llm_service
    app.state.llm_connection_service = resolved_llm_connection_service
    app.state.personal_settings_service = resolved_personal_settings_service
    app.state.account_service = resolved_account_service
    app.state.file_service = resolved_file_service
    app.state.processing_service = resolved_processing_service
    app.state.management_service = resolved_management_service
    app.state.consultation_service = resolved_consultation_service
    app.state.retrieval_service = resolved_retrieval_service
    app.state.answer_service = resolved_answer_service
    app.state.retention_service = resolved_retention_service
    app.state.feedback_service = resolved_feedback_service
    app.state.vector_store = resolved_vector_store

    app.include_router(health_router)
    app.include_router(create_auth_router(resolved_auth_service, resolved_audit_service))
    app.include_router(create_authorization_router(resolved_auth_service))
    app.include_router(create_audit_router(resolved_auth_service, resolved_audit_service))
    app.include_router(create_mail_router(resolved_auth_service, resolved_mail_service))
    app.include_router(
        create_llm_router(resolved_auth_service, resolved_llm_service, resolved_llm_connection_service)
    )
    app.include_router(
        create_llm_blocking_router(resolved_auth_service, resolved_llm_connection_service)
    )
    app.include_router(
        create_personal_settings_router(
            resolved_auth_service,
            resolved_personal_settings_service,
        )
    )
    app.include_router(create_account_router(resolved_auth_service, resolved_account_service))
    app.include_router(create_retention_router(resolved_auth_service, resolved_retention_service))
    app.include_router(
        create_feedback_router(resolved_auth_service, resolved_feedback_service, resolved_history_service)
    )
    app.include_router(create_issues_router(resolved_auth_service, resolved_issue_service))
    app.include_router(
        create_files_router(
            resolved_auth_service,
            resolved_file_service,
            resolved_processing_service,
            resolved_management_service,
        )
    )
    app.include_router(
        create_search_router(
            resolved_auth_service,
            resolved_consultation_service,
            resolved_retrieval_service,
            resolved_answer_service,
        )
    )

    @app.exception_handler(RequestValidationError)
    async def handle_request_validation_error(_request, exc: RequestValidationError):
        return validation_error("Request validation failed.", details=exc.errors())

    @app.exception_handler(AppError)
    async def handle_app_error(_request, exc: AppError):
        return app_error_to_response(exc.code, exc.message, details=exc.details)

    @app.get("/api/debug/error/{kind}", include_in_schema=False)
    async def debug_error(kind: str):
        if not resolved_settings.debug_error_routes:
            raise AppError("processing_failed", "Debug error routes are disabled.")
        if kind == "authentication":
            raise AppError("authentication_failed", "Authentication failed.")
        if kind == "authorization":
            raise AppError("authorization_failed", "Authorization failed.")
        if kind == "processing":
            raise AppError("processing_failed", "Processing failed.")
        return success_response({"kind": kind})

    @app.get("/api/debug/validation/{item_id}", include_in_schema=False)
    async def debug_validation(item_id: int):
        return success_response({"item_id": item_id})

    return app


app = create_app()

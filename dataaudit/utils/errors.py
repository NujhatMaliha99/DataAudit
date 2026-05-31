class DataAuditError(Exception):
    pass


class FileLoadError(DataAuditError):
    pass


class ColumnNotFoundError(DataAuditError):
    pass

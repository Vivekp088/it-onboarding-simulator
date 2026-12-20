"""Backward-compatible entry point for the onboarding CLI."""
if __name__ == "__main__":
    from runpy import run_module

    run_module("onboarding.workflow", run_name="__main__")
else:
    from onboarding.workflow import CHECKS, clean, create, export_staff, open_db, record, status

    __all__ = ["CHECKS", "clean", "create", "export_staff", "open_db", "record", "status"]

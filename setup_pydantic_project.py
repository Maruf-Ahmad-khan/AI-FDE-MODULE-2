
from __future__ import annotations

import logging
import subprocess
import sys
import venv

from dataclasses import dataclass
from pathlib import Path


# ==================================================
# 1. LOGGING CONFIGURATION
# ==================================================

logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s: %(message)s"
)

logger = logging.getLogger(__name__)


# ==================================================
# 2. PROJECT CONFIGURATION
# ==================================================

@dataclass(frozen=True)
class ProjectConfig:
    root_dir: Path
    project_name: str = "pydantic-practice"
    module_name: str = "pydantic_practice"

    @property
    def project_dir(self) -> Path:
        return (
            self.root_dir
            / "Module-2"
            / self.project_name
        )

    @property
    def venv_dir(self) -> Path:
        return self.project_dir / ".venv"

    @property
    def venv_python(self) -> Path:
        if sys.platform == "win32":
            return self.venv_dir / "Scripts" / "python.exe"

        return self.venv_dir / "bin" / "python"


# ==================================================
# 3. PROJECT FILE CONTENTS
# ==================================================

def get_project_files(
    config: ProjectConfig
) -> dict[Path, str]:

    source_dir = (
        Path("src")
        / config.module_name
    )

    return {

        Path("pyproject.toml"): """
[build-system]
requires = ["setuptools>=68"]
build-backend = "setuptools.build_meta"

[project]
name = "pydantic-practice"
version = "0.1.0"
description = "Pydantic data validation practice project"
requires-python = ">=3.10"
dependencies = [
    "pydantic>=2,<3"
]

[project.optional-dependencies]
dev = [
    "pytest>=8"
]

[tool.setuptools]
package-dir = {"" = "src"}

[tool.setuptools.packages.find]
where = ["src"]

[tool.pytest.ini_options]
testpaths = ["tests"]
pythonpath = ["src"]
""",

        Path(".gitignore"): """
.venv/
__pycache__/
*.py[cod]
.pytest_cache/
.coverage
htmlcov/
.env
.vscode/
""",

        Path("README.md"): """
# Pydantic Practice

A practical project for learning Pydantic v2.

## Install dependencies

    python -m pip install -e ".[dev]"

## Run application

    python -m pydantic_practice.main

## Run tests

    python -m pytest -v
""",

        source_dir / "__init__.py": '''
"""Pydantic practice package."""
''',

        source_dir / "models.py": '''
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, StrictInt


class Order(BaseModel):
    """Validated restaurant order model."""

    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True
    )

    customer_name: str = Field(
        min_length=2,
        max_length=100
    )

    quantity: StrictInt = Field(
        gt=0
    )

    price: float = Field(
        ge=0
    )

    special_instructions: str | None = None

    order_status: Literal[
        "pending",
        "confirmed",
        "preparing",
        "completed",
        "cancelled"
    ] = "pending"
''',

        source_dir / "main.py": '''
from pydantic_practice.models import Order


def create_sample_order() -> Order:
    """Create a valid sample restaurant order."""

    return Order(
        customer_name="Maruf",
        quantity=2,
        price=150,
        special_instructions="No onions"
    )


def display_order(order: Order) -> None:
    """Display validated order information."""

    print("\\nORDER CREATED SUCCESSFULLY")
    print("=" * 35)

    print("Customer:", order.customer_name)
    print("Quantity:", order.quantity)
    print("Price:", order.price)
    print("Instructions:", order.special_instructions)
    print("Status:", order.order_status)

    print("\\nComplete Order Data:")
    print(order.model_dump())


def main() -> None:
    order = create_sample_order()
    display_order(order)


if __name__ == "__main__":
    main()
''',

        Path("tests") / "test_orders.py": '''
import pytest

from pydantic import ValidationError
from pydantic_practice.models import Order


def test_valid_order():

    order = Order(
        customer_name="Maruf",
        quantity=2,
        price=150
    )

    assert order.customer_name == "Maruf"
    assert order.quantity == 2
    assert order.order_status == "pending"


def test_negative_quantity_is_rejected():

    with pytest.raises(ValidationError):

        Order(
            customer_name="Maruf",
            quantity=-2,
            price=150
        )


def test_zero_price_is_allowed():

    order = Order(
        customer_name="Maruf",
        quantity=1,
        price=0
    )

    assert order.price == 0


def test_string_quantity_is_rejected():

    with pytest.raises(ValidationError):

        Order(
            customer_name="Maruf",
            quantity="2",
            price=150
        )
''',

        Path("docs") / "pydantic_notes.md": """
# Pydantic Data Validation

## Topics

- BaseModel
- Required and optional fields
- Field constraints
- StrictInt
- ValidationError
- Model configuration
- Automated testing

## Learning Objective

Understand how Pydantic validates incoming data
before it enters an application.
"""
    }


# ==================================================
# 4. ENVIRONMENT VALIDATION
# ==================================================

def validate_environment() -> None:

    if sys.version_info < (3, 10):
        raise RuntimeError(
            "Python 3.10 or higher is required."
        )

    logger.info(
        "Python version: %s",
        sys.version.split()[0]
    )


# ==================================================
# 5. CREATE DIRECTORIES
# ==================================================

def create_directories(
    config: ProjectConfig
) -> None:

    directories = [
        config.project_dir / "src" / config.module_name,
        config.project_dir / "tests",
        config.project_dir / "docs"
    ]

    for directory in directories:
        directory.mkdir(
            parents=True,
            exist_ok=True
        )

    logger.info("Project directories created.")


# ==================================================
# 6. CREATE VIRTUAL ENVIRONMENT
# ==================================================

def create_virtual_environment(
    config: ProjectConfig
) -> None:

    if config.venv_dir.exists():
        logger.info("Virtual environment already exists.")
        return

    logger.info("Creating virtual environment...")

    venv.create(
        env_dir=config.venv_dir,
        with_pip=True
    )

    logger.info("Virtual environment created.")


# ==================================================
# 7. WRITE PROJECT FILES
# ==================================================

def write_project_files(
    config: ProjectConfig
) -> None:

    project_files = get_project_files(config)

    for relative_path, content in project_files.items():

        file_path = config.project_dir / relative_path

        file_path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        # Never overwrite existing user work.
        if file_path.exists():
            logger.info(
                "Skipping existing file: %s",
                relative_path
            )
            continue

        file_path.write_text(
            content.strip() + "\n",
            encoding="utf-8"
        )

        logger.info(
            "Created: %s",
            relative_path
        )


# ==================================================
# 8. RUN EXTERNAL COMMANDS
# ==================================================

def run_command(
    command: list[str],
    working_directory: Path
) -> None:

    logger.info("Executing: %s", " ".join(command))

    subprocess.run(
        command,
        cwd=working_directory,
        check=True
    )


# ==================================================
# 9. INSTALL PROJECT DEPENDENCIES
# ==================================================

def install_dependencies(
    config: ProjectConfig
) -> None:

    logger.info("Upgrading pip...")

    run_command(
        [
            str(config.venv_python),
            "-m",
            "pip",
            "install",
            "--upgrade",
            "pip"
        ],
        config.project_dir
    )

    logger.info("Installing project dependencies...")

    run_command(
        [
            str(config.venv_python),
            "-m",
            "pip",
            "install",
            "-e",
            ".[dev]"
        ],
        config.project_dir
    )

    logger.info("Dependencies installed.")


# ==================================================
# 10. DISPLAY PROJECT STRUCTURE
# ==================================================

def display_project_structure(
    config: ProjectConfig
) -> None:

    logger.info("PROJECT STRUCTURE")

    for path in sorted(config.project_dir.rglob("*")):

        if ".venv" in path.parts:
            continue

        relative_path = path.relative_to(
            config.project_dir
        )

        print(relative_path)


# ==================================================
# 11. RUN APPLICATION
# ==================================================

def run_application(
    config: ProjectConfig
) -> None:

    logger.info("Running Pydantic application...")

    run_command(
        [
            str(config.venv_python),
            "-m",
            f"{config.module_name}.main"
        ],
        config.project_dir
    )


# ==================================================
# 12. RUN AUTOMATED TESTS
# ==================================================

def run_tests(
    config: ProjectConfig
) -> None:

    logger.info("Running automated tests...")

    run_command(
        [
            str(config.venv_python),
            "-m",
            "pytest",
            "-v"
        ],
        config.project_dir
    )


# ==================================================
# 13. APPLICATION ORCHESTRATOR
# ==================================================

def main() -> None:

    config = ProjectConfig(
        root_dir=Path(__file__).resolve().parent
    )

    try:

        validate_environment()

        create_directories(config)

        create_virtual_environment(config)

        write_project_files(config)

        install_dependencies(config)

        display_project_structure(config)

        run_application(config)

        run_tests(config)

        logger.info("PROJECT SETUP COMPLETED!")
        logger.info(
            "Project location: %s",
            config.project_dir
        )

    except (OSError, RuntimeError, subprocess.CalledProcessError) as error:

        logger.exception(
            "Project setup failed: %s",
            error
        )

        raise SystemExit(1) from error


# ==================================================
# 14. ENTRY POINT
# ==================================================

if __name__ == "__main__":
    main()

from __future__ import annotations

import subprocess
from dataclasses import dataclass
from pathlib import Path


class LocalMecoError(RuntimeError):
    pass


@dataclass(frozen=True)
class LocalMecoPaths:
    root: Path
    repo: Path
    java_exe: Path
    classes_dir: Path
    classpath_file: Path

    @classmethod
    def discover(cls, root: Path | None = None) -> "LocalMecoPaths":
        workspace_root = root or Path(__file__).resolve().parents[1]
        repo = workspace_root / "vendor" / "eastmod_codeConverter_meco"
        java_exe = workspace_root / ".tools" / "jdk11" / "jdk-11.0.30+7" / "bin" / "java.exe"
        classes_dir = repo / "target" / "classes"
        classpath_file = repo / "target" / "classpath.txt"
        return cls(
            root=workspace_root,
            repo=repo,
            java_exe=java_exe,
            classes_dir=classes_dir,
            classpath_file=classpath_file,
        )


class LocalMecoRunner:
    def __init__(self, root: Path | None = None) -> None:
        self.paths = LocalMecoPaths.discover(root)

    def availability_error(self) -> str | None:
        if not self.paths.repo.exists():
            return f"Local MECO repository not found: {self.paths.repo}"
        if not self.paths.java_exe.exists():
            return f"Portable Java runtime not found: {self.paths.java_exe}"
        if not self.paths.classes_dir.exists():
            return f"Compiled MECO classes not found: {self.paths.classes_dir}"
        if not self.paths.classpath_file.exists():
            return f"MECO classpath file not found: {self.paths.classpath_file}"
        return None

    def is_available(self) -> bool:
        return self.availability_error() is None

    def convert(self, mode: str, text: str) -> str:
        error = self.availability_error()
        if error:
            raise LocalMecoError(error)

        classpath = "target/classes;" + self.paths.classpath_file.read_text(encoding="utf-8").strip()
        command = [
            str(self.paths.java_exe),
            "-Dfile.encoding=UTF-8",
            "-cp",
            classpath,
            "com.zvvnmod.meco.cli.LocalConvertCli",
            mode,
        ]

        completed = subprocess.run(
            command,
            input=text.encode("utf-8"),
            cwd=self.paths.repo,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            check=False,
        )
        if completed.returncode != 0:
            stderr = completed.stderr.decode("utf-8", errors="replace").strip()
            raise LocalMecoError(stderr or f"Local MECO exited with code {completed.returncode}")
        return completed.stdout.decode("utf-8", errors="strict")
# Runs the same checks as CI (.github/workflows/ci.yml), starting from a fresh restore.
# Keep the two in step: if a command changes in one, change it in the other.
# Usage: `make check`. Needs `make`, which Windows doesn't include by default.
# Commands must be indented with a tab, not spaces (see .editorconfig).

SOLUTION = Qonda.slnx
CONFIGURATION = Release

.PHONY: check restore format build test clean

check: format test

# --force re-runs the restore, and with it NuGet's security audit, as on CI's fresh machine.
restore:
	dotnet restore $(SOLUTION) --force

format: restore
	dotnet format $(SOLUTION) --verify-no-changes --no-restore

build: restore
	dotnet build $(SOLUTION) --no-restore --configuration $(CONFIGURATION) -warnaserror

test: build
	dotnet test --solution $(SOLUTION) --no-build --configuration $(CONFIGURATION)

clean:
	dotnet clean $(SOLUTION) --configuration $(CONFIGURATION)

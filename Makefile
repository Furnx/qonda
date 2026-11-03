SOLUTION = Qonda.slnx

.PHONY: restore format build test check clean

restore:
	dotnet restore $(SOLUTION) --force

format:
	dotnet format $(SOLUTION) --verify-no-changes

build:
	dotnet build $(SOLUTION) -warnaserror

test:
	dotnet test --solution $(SOLUTION)

check: restore format build test

clean:
	dotnet clean $(SOLUTION)
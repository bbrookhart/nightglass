.PHONY: install test check doctor demo verify clean

install:
	uv sync

test:
	PYTHONPATH=src python3 -m unittest discover -s tests -p 'test_*.py' -v

check: test
	PYTHONPATH=src python3 -m compileall -q src tests

doctor:
	PYTHONPATH=src python3 -m nightglass doctor

demo:
	PYTHONPATH=src python3 -m nightglass campaign run --scenarios NG-EXEC-01,NG-SOC-01 --defenses D0,D3,D4,D6,D8 --output evidence/demo

verify:
	PYTHONPATH=src python3 -m nightglass verify evidence/demo

clean:
	find src tests -type d -name __pycache__ -prune -exec rm -r {} +

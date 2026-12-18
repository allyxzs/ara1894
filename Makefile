.PHONY: test demo grafico serve assets check clean
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1894 demo
grafico:
	./bin/ara1894 grafico assets/grafico.svg
serve:
	./bin/ara1894 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1894 grafico /tmp/ara1894-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1894-grafico-check.svg
	./bin/ara1894 demo > /dev/null
	./bin/ara1894 route exemplo/wineries.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +

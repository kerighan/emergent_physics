# Fabrique le livre à partir de chapters/*.md  (voir README.md)
.PHONY: livre figures cours blender tex propre

livre:            ## le PDF (les figures manquantes sont générées)
	python3 -m livre

figures:          ## tout régénérer : simulations, figures, nombres, puis le PDF
	python3 -m livre --figures

cours:            ## version « cours » : ajoute les feuilles d'exercices chN_exercices.md
	python3 -m livre --exercices -o cours.pdf

blender:          ## les maquettes des établis rendues avec Blender (voir README), puis le PDF
	python3 -m livre --blender

tex:              ## seulement build/livre.tex
	python3 -m livre --tex

propre:
	rm -rf build

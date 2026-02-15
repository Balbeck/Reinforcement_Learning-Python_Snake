#!/bin/bash

python3 -m venv python_game_env
source python_game_env/bin/activate
pip install --upgrade pip
pip install -r ./requirements.txt

# Text Selector (ComfyUI Node)

A simple ComfyUI node that lets you choose one text from up to 10 inputs.

## Features
- 10 text fields (`txt_1` to `txt_10`)
- Select how many inputs to use by typing a number (e.g. `"3"`, `"9"`)
- Choose which text becomes the output by typing an index (e.g. `"2"`)

## Usage
1. Fill as many text fields as you want (up to 10).
2. Set `inputs_count_text` to the number of active inputs.
3. Set `choice_index_text` to pick which one to output.
4. Connect the output anywhere a STRING is needed.

## Installation
Place the folder in:
ComfyUI/custom_nodes/comfyui_txt_selector

yaml
Copy code
Restart ComfyUI. The node appears under:
UnaCustom / Text Selector

pgsql
Copy code

## Output
- **text** → the selected text based on your index.
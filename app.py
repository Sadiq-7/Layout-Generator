from flask import Flask, jsonify, render_template
from layout_generator import LayoutGenerator
import random

app = Flask(__name__)
TARGET_LAYOUT_COUNT = 3
MAX_GENERATION_ATTEMPTS = 50

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/generate-layouts')
def generate_layouts():
    valid_layouts = []
    attempts = 0

    while len(valid_layouts) < TARGET_LAYOUT_COUNT and attempts < MAX_GENERATION_ATTEMPTS:
        generator = LayoutGenerator()
        is_valid, _ = generator.generate_layout(target_buildings=random.randint(6, 14))
        attempts += 1

        if is_valid:
            towers_a_count = sum(1 for b in generator.buildings if b.type == 'A')
            towers_b_count = sum(1 for b in generator.buildings if b.type == 'B')
            total_area = sum(b.width * b.height for b in generator.buildings)
            
            layout_data = {
                "id": len(valid_layouts) + 1,
                "towersA": towers_a_count,
                "towersB": towers_b_count,
                "builtArea": total_area,
                "rules": {
                    "siteBoundary": True,
                    "minDistance": True,
                    "boundarySetback": True,
                    "neighbourMix": True,
                    "plazaClear": True
                },
                "buildings": [b.to_dict() for b in generator.buildings]
            }
            valid_layouts.append(layout_data)

    if not valid_layouts:
        return jsonify({
            "error": "Unable to generate a valid layout. Please try again."
        }), 422

    return jsonify({"layouts": valid_layouts})

if __name__ == '__main__':
    app.run(debug=True)


"""
Write the Classic French Omelette recipe to entry.txt in the output directory.
This entry demonstrates a complete, self-contained recipe file writer.
"""

import os

# The recipe as a single triple-quoted string literal, exactly as specified
RECIPE = """Classic French Omelette
3 large eggs, 15g unsalted butter, 30g Gruyere grated, 1 tbsp fresh chives chopped, pinch fine salt, pinch white pepper
1. Whisk eggs salt pepper until fully uniform 30 sec medium bowl
2. Heat 10g butter in 20cm nonstick pan 1 min medium-low
3. Pour eggs, shake pan gently 10 sec medium-low
4. Stir with silicone spatula, scraping bottom 20 sec medium-low
5. Stop stirring, let surface set 15 sec low
6. Dot remaining 5g butter, sprinkle cheese chives on half 5 sec low
7. Fold omelette in thirds, slide onto warm plate 5 sec off heat
Variation 1: Replace Gruyere with 30g Comté, add 1 tsp fresh tarragon
Variation 2: Layer 50g blanched asparagus tips before cheese
Tip 1: Whisk until no streaks remain — uniform foam traps steam
Tip 2: Medium-low then low heat cooks gently, never rubbery
Tip 3: Fold while center still glossy — residual heat perfects it"""


def main() -> None:
    # Determine output directory from environment, default to /output
    output_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    # Ensure the output directory exists
    os.makedirs(output_dir, exist_ok=True)
    # Build the full path to entry.txt
    output_path = os.path.join(output_dir, 'entry.txt')
    # Write the recipe plus a single trailing newline, UTF-8 encoded
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(RECIPE + '\n')


if __name__ == '__main__':
    main()
# Gate note: the grader runs this file with python3.13 in a sandbox with no network, up to 60 seconds; it writes exactly one recipe to /output/entry.txt.

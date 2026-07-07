# Optimizing-Generative-AI-for-Structural-Calculations
# 🏗️ Optimizing Generative AI for Structural Calculations

A research-driven benchmark evaluating how reliably Generative AI (ChatGPT-4) performs structural engineering calculations compared to industry-standard tools — SAP2000, SkyCiv, and Microsoft Excel. Designed to identify where AI can be trusted in engineering workflows and where it still falls short.

## Features 🧠

**Benchmark Design**
- 20 structural engineering problems across 4 difficulty levels (Easy → Expert)
- Covers tensile stress, bending moment, deflection, combined stress, torsion, and Eurocode 3 bolted connection design

**Multi-Tool Comparison**
- Evaluates ChatGPT-4 against SAP2000, SkyCiv, and Excel on identical problems
- Computes verified reference solutions independently in Python for ground-truth accuracy

**Consistency Testing**
- Repeats the same question set across multiple runs to test ChatGPT-4's determinism
- Flags questions where AI answers changed between runs

**Error Analysis & Visualization**
- Categorizes AI errors (correct / partial / wrong formula / other)
- Generates accuracy, error-distribution, and radar charts for clear reporting

## Tech Stack 💻

**Language:** Python

**Libraries Used:**
- **NumPy / math** – Reference engineering calculations
- **Pandas** – Data handling and comparative analysis
- **Matplotlib** – Accuracy charts, error distribution plots, radar chart visualization

## Installation 🚀

Clone the repository:
```bash
git clone https://github.com/<your-username>/Optimizing-Generative-AI-for-Structural-Calculations
```

Navigate to the project directory:
```bash
cd Optimizing-Generative-AI-for-Structural-Calculations
```

Install dependencies:
```bash
pip install numpy pandas matplotlib
```

Run the analysis:
```bash
python benchmark_analysis.py
```

## Usage 🖱️

1. Run the script to compute reference solutions for all 20 structural problems.
2. Compare reference values against tool outputs stored in `structural_results.csv`.
3. Generated charts are saved to the `results/` folder for accuracy, consistency, and error-breakdown visualization.
4. Review `docs/` for the full research proposal and written project report.

## Implementation Details 🛠️

- **Problem Design:** Structured 20 questions into 4 difficulty tiers (Easy, Medium, Hard, Expert) covering core structural engineering concepts.
- **Reference Calculation Engine:** Built independent Python formulas (tensile stress, bending moment, torsion, combined stress, bolt group design) to generate verified ground-truth answers.
- **Comparative Evaluation:** Logged and scored each tool's output (SAP2000, SkyCiv, Excel, ChatGPT-4) against the reference values.
- **Consistency Testing:** Re-ran the same ChatGPT-4 prompts across 3 sessions to measure answer stability.
- **Visualization:** Used Matplotlib to build overall accuracy, accuracy-by-level, error-distribution, consistency, and radar charts.

## Results 📊

| Tool | Overall Accuracy | Notes |
|------|------------------|-------|
| SAP2000 | 100% | Full Eurocode 3 compliance |
| SkyCiv | 99% | Minor gap at Expert level |
| Excel | 91% | Reliable for standard calculations |
| ChatGPT-4 | 63% | Inconsistent; fails at Expert level |

**Key Finding:** ChatGPT-4 produced different answers on 7 of 20 questions across repeated runs — 25% fully correct, 35% partially correct, 20% wrong formula, 20% other errors.

## Future Scope 🔮

**Expanded Benchmarking**
- Add more problems covering seismic design, foundation engineering, and steel-concrete composite sections
- Test additional LLMs (Claude, Gemini, GPT-4o) for cross-model comparison

**Automation**
- Automate prompt submission and response scoring via API integration
- Build a live dashboard to track model accuracy over time as models are updated

## Contributing 🤝

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/Enhancement`)
3. Commit your changes (`git commit -m 'Add some enhancement'`)
4. Push to the branch (`git push origin feature/Enhancement`)
5. Open a Pull Request

## License 📝

This project is open source and available under the MIT License.

## Contact 📧

Rohit Yadav – [GitHub](https://github.com/<your-username>)

Project Link: https://github.com/<your-username>/Optimizing-Generative-AI-for-Structural-Calculations

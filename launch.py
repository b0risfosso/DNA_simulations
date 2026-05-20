import subprocess
import sys
from pathlib import Path

SIM_DIR = Path(__file__).parent / "simulations"

SIMULATIONS = [
    ("CRISPR cutting DNA", "crispr_cutting_dna_ai_simulation.py"),
    ("DNA double helix replication", "dna_double_helix_replication_ai_simulation.py"),
    ("DNA mutation and repair", "dna_mutation_repair_ai_simulation.py"),
    ("DNA packaging into chromosomes", "dna_packaging_chromosome_ai_simulation.py"),
    ("DNA transcription into RNA", "dna_transcription_rna_ai_vpython_fixed.py"),
]

def main():
    print("\nDNA Simulation Pack\n")
    for i, (title, _) in enumerate(SIMULATIONS, start=1):
        print(f"{i}. {title}")

    choice = input("\nChoose a simulation number: ").strip()

    try:
        index = int(choice) - 1
        title, filename = SIMULATIONS[index]
    except Exception:
        print("Invalid choice.")
        return

    path = SIM_DIR / filename
    print(f"\nLaunching: {title}\n")
    subprocess.run([sys.executable, str(path)])

if __name__ == "__main__":
    main()
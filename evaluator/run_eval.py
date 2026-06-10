import os
import json
import re
import requests
import tkinter as tk
from tkinter import filedialog

# --- Local Ollama API Parameters ---
OLLAMA_URL = "http://localhost:11434/api/generate"
JUDGE_MODEL = "llama3"

def query_judge(prompt_content):
    """
    Sends the prompt to Ollama, extracts the JSON block using Regex, 
    and normalizes the grading keys to prevent case-sensitive key misses.
    """
    payload = {
        "model": JUDGE_MODEL, 
        "prompt": prompt_content, 
        "stream": False,
        "format": "json"  # Instructs Ollama to enforce valid JSON syntax
    }
    try:
        response = requests.post(OLLAMA_URL, json=payload)
        response.raise_for_status()
        raw_text = response.json().get('response', '')
        
        # Regex search to extract the outermost JSON structure {...}
        match = re.search(r'\{.*\}', raw_text, re.DOTALL)
        if match:
            extracted_json = match.group(0)
            parsed_data = json.loads(extracted_json)
            
            # Normalize dictionary keys to handle capitalization variance (e.g., 'accuracy' vs 'Accuracy')
            normalized_scores = {}
            for key, value in parsed_data.items():
                norm_key = key.strip().capitalize()
                if norm_key in ["Accuracy", "Completeness", "Readability"]:
                    try:
                        normalized_scores[norm_key] = float(value)
                    except (ValueError, TypeError):
                        normalized_scores[norm_key] = 0.0
            
            # Verify that all required metrics exist in the parsed object
            for metric in ["Accuracy", "Completeness", "Readability"]:
                if metric not in normalized_scores:
                    normalized_scores[metric] = 0.0
                    
            return normalized_scores
        return None
    except Exception as e:
        print(f"   [!] Network or parsing failure during Ollama transaction: {e}")
        return None

def grade_module_pair(source_text, doc_text):
    """Packages and prompts the judge to compare a specific source script with its summary file."""
    prompt = f"""
    Analyze the provided raw source code against its generated documentation. Compare them line-by-line and grade them.
    
    [RAW SOURCE CODE]
    {source_text}
    
    [GENERATED MODULE DOCUMENTATION]
    {doc_text}
    
    Assign a numerical grade from 1.0 to 10.0 for each core criterion:
    1. Accuracy (Is the summary factually correct to the syntax without introducing imaginary logic?)
    2. Completeness (Are all functions, definitions, variables, and parameters fully accounted for?)
    3. Readability (Is the engineering Markdown clearly formatted, logical, and easy to read?)
    
    Return your evaluation strictly within this exact JSON scheme:
    {{"Accuracy": 0.0, "Completeness": 0.0, "Readability": 0.0}}
    """
    return query_judge(prompt)

def grade_global_file(entire_codebase_summary, global_doc_text, file_type):
    """Packages and prompts the judge to compare project-wide context files with the general layout."""
    prompt = f"""
    Evaluate this system-wide layout file ({file_type}) against the overall repository directory profile.
    
    [ENTIRE REPOSITORY SCRIPT IDENTIFIERS & CONTEXT]
    {entire_codebase_summary}
    
    [GENERATED SYSTEM-WIDE FILE CONTENT]
    {global_doc_text}
    
    Assign a numerical grade from 1.0 to 10.0 for each core criterion based on its high-level synthesis quality:
    1. Accuracy (Does it accurately map dependency paths, execution lifecycles, and logs without inventing histories?)
    2. Completeness (Does it represent the directory structure and main programmatic design requirements fully?)
    3. Readability (Is it a professional-grade, cohesive documentation asset?)
    
    Return your evaluation strictly within this exact JSON scheme:
    {{"Accuracy": 0.0, "Completeness": 0.0, "Readability": 0.0}}
    """
    return query_judge(prompt)

# --- Interactive Directory Selector Windows ---
root_win = tk.Tk()
root_win.withdraw()
root_win.attributes('-topmost', True)

print("==================================================")
print("     SELECT YOUR REPOSITORY FOLDERS VIA POP-UPS   ")
print("==================================================\n")

print("👉 POP-UP: Please select your RAW SOURCE CODE folder (e.g., 'bottle')...")
SOURCE_REPO = filedialog.askdirectory(title="Select Raw Source Code Repo (Input)")

print("👉 POP-UP: Please select your GENERATED DOCUMENTATION folder (where README sits)...")
OUTPUT_DIR = filedialog.askdirectory(title="Select Generated Documentation Folder (Output)")

if not SOURCE_REPO or not OUTPUT_DIR:
    print("[!] Error: Interactive selection cancelled. Exiting evaluation pipeline.")
    exit()

# Metric Accumulators
total_acc, total_comp, total_read = 0.0, 0.0, 0.0
module_count = 0
global_count = 0
codebase_context_summary = ""

print("\n==================================================")
print("     INITIALIZING REPOSITORY EVALUATION ENGINE     ")
print("==================================================\n")

# Phase 1: Context Gathering for Macro Audits
print("Phase 1: Accumulating project-wide repository context...")
for root, _, files in os.walk(SOURCE_REPO):
    for file in files:
        if file.endswith((".py", ".js", ".go", ".cpp", ".rs")):
            codebase_context_summary += f"- File: {file}\n"
            try:
                # Extract first 300 characters of each script to construct a safe context footprint
                snippet = open(os.path.join(root, file), "r", encoding="utf-8", errors="ignore").read()[:300]
                codebase_context_summary += f"  Preview Snippet:\n{snippet}\n\n"
            except Exception as e:
                pass

# Phase 2: Granular File-by-File Module Evaluation
print("\nPhase 2: Running granular script-to-module evaluation loop...")
# Check for 'modules' folder in a case-insensitive manner
modules_folder_name = next((d for d in os.listdir(OUTPUT_DIR) if d.lower() == "modules"), None)

if modules_folder_name:
    modules_path = os.path.join(OUTPUT_DIR, modules_folder_name)
    generated_md_files = os.listdir(modules_path)
    
    for root, _, files in os.walk(SOURCE_REPO):
        for file in files:
            if file.endswith((".py", ".js", ".go", ".cpp", ".rs")):
                code_path = os.path.join(root, file)
                base_name = os.path.splitext(file)[0].lower()
                
                # Match code file to corresponding documentation file
                matched_md = next((m for m in generated_md_files if base_name in m.lower()), None)
                
                if matched_md:
                    doc_path = os.path.join(modules_path, matched_md)
                    c_text = open(code_path, "r", encoding="utf-8", errors="ignore").read()
                    d_text = open(doc_path, "r", encoding="utf-8", errors="ignore").read()
                    
                    scores = grade_module_pair(c_text, d_text)
                    if scores:
                        acc = scores["Accuracy"]
                        comp = scores["Completeness"]
                        read = scores["Readability"]
                        print(f" -> Graded Module: {file} ◄──► modules/{matched_md}")
                        print(f"    [Acc: {acc} | Comp: {comp} | Read: {read}]")
                        
                        total_acc += acc
                        total_comp += comp
                        total_read += read
                        module_count += 1
else:
    print(" [!] Warning: No 'modules' directory detected. Skipping granular code matching phase.")

# Phase 3: High-Level Global Document Evaluation
print("\nPhase 3: Running global synthesis document evaluations...")
all_output_files = os.listdir(OUTPUT_DIR)

global_targets = {
    "README": ["readme", "readme.md"],
    "Architecture Overview": ["architecture_overview", "architecture_overview.md", "architecture"],
    "Recent Changes Log": ["recent_changes", "recent_changes.md", "changes"]
}

for file_type, keywords in global_targets.items():
    matched_filename = next((f for f in all_output_files if f.lower() in keywords), None)
    
    if matched_filename:
        file_path = os.path.join(OUTPUT_DIR, matched_filename)
        g_text = open(file_path, "r", encoding="utf-8", errors="ignore").read()
        
        g_scores = grade_global_file(codebase_context_summary, g_text, file_type)
        if g_scores:
            acc = g_scores["Accuracy"]
            comp = g_scores["Completeness"]
            read = g_scores["Readability"]
            print(f" -> Graded Global Asset: {matched_filename}")
            print(f"    [Acc: {acc} | Comp: {comp} | Read: {read}]")
            
            total_acc += acc
            total_comp += comp
            total_read += read
            global_count += 1

# --- Phase 4: Output Normalized Cumulative Averages ---
total_units = module_count + global_count

if total_units > 0:
    print("\n" + "="*50)
    print("       FINAL WHOLE-REPOSITORY PORTFOLIO ANALYSIS   ")
    print("="*50)
    print(f"Total Nested Modules Tested:  {module_count}")
    print(f"Total Global Assets Audited:  {global_count}")
    print(f"Total Evaluated Entities:     {total_units}")
    print("-"*50)
    print(f"Average Pipeline Accuracy:     {round(total_acc / total_units, 2)} / 10.0")
    print(f"Average Pipeline Completeness: {round(total_comp / total_units, 2)} / 10.0")
    print(f"Average Pipeline Readability:  {round(total_read / total_units, 2)} / 10.0")
    print("="*50)
else:
    print("\n[!] Process completed with zero entity pairs successfully graded.")
import json
from pathlib import Path
import uuid

import streamlit as st

DATA_FILE = Path(__file__).with_name("tasks.json")


def load_tasks():
    if not DATA_FILE.exists():
        return []
    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        return []


def save_tasks(tasks):
    with DATA_FILE.open("w", encoding="utf-8") as file:
        json.dump(tasks, file, ensure_ascii=False, indent=2)


if "tasks" not in st.session_state:
    st.session_state.tasks = load_tasks()

st.set_page_config(page_title="Gestionnaire de tâches", page_icon="✅")
st.title("📋 Gestionnaire de tâches")
st.caption("Gérez vos tâches simplement et gardez votre progression en sauvegarde")

with st.form("add_task_form", clear_on_submit=True):
    task_title = st.text_input("Ajouter une nouvelle tâche", placeholder="Ex. Préparer le rapport")
    submitted = st.form_submit_button("Ajouter")

    if submitted:
        cleaned_title = task_title.strip()
        if cleaned_title:
            st.session_state.tasks.append(
                {"id": str(uuid.uuid4())[:8], "title": cleaned_title, "done": False}
            )
            save_tasks(st.session_state.tasks)
            st.success(f"Tâche ajoutée : {cleaned_title}")
            st.rerun()
        else:
            st.warning("Veuillez saisir un nom de tâche.")

st.divider()

st.subheader("Vos tâches")

if not st.session_state.tasks:
    st.info("Aucune tâche pour le moment. Ajoutez-en une pour commencer.")
else:
    for task in st.session_state.tasks:
        col1, col2 = st.columns([0.8, 0.2])

        is_done = col1.checkbox(
            task["title"],
            value=task["done"],
            key=f"done_{task['id']}",
        )
        if is_done != task["done"]:
            task["done"] = is_done
            save_tasks(st.session_state.tasks)
            st.rerun()

        if col2.button("Supprimer", key=f"del_{task['id']}"):
            st.session_state.tasks = [t for t in st.session_state.tasks if t["id"] != task["id"]]
            save_tasks(st.session_state.tasks)
            st.rerun()

st.divider()

completed_count = sum(1 for task in st.session_state.tasks if task["done"])
total_count = len(st.session_state.tasks)

if total_count > 0:
    st.progress(completed_count / total_count if total_count else 0)
    st.write(f"📊 Progression : {completed_count}/{total_count} tâche(s) complétée(s)")
else:
    st.write("📌 Aucune tâche à afficher.")

    st.write("Bienvenue chez Nassim Elmasoudi!")

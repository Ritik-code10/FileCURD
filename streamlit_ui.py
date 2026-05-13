import streamlit as st
from pathlib import Path
import os
import shutil

st.set_page_config(page_title="CRUD File Manager", layout="centered")

st.title("📁 CRUD File Management System")

# ---------------- FILE FUNCTIONS ---------------- #

def create_file(file_name, content):
    p = Path(file_name)

    if p.exists():
        return "File already exists!"

    with open(p, "w") as file:
        file.write(content)

    return "File created successfully!"


def read_file(file_name):
    p = Path(file_name)

    if p.exists():
        with open(p, "r") as file:
            return file.read()

    return "File not found!"


def update_file(file_name, content, mode):
    p = Path(file_name)

    if not p.exists():
        return "File does not exist!"

    if mode == "Overwrite":
        open_mode = "w"
    else:
        open_mode = "a"

    with open(p, open_mode) as file:
        file.write(content)

    return "File updated successfully!"


def delete_file(file_name):
    p = Path(file_name)

    if p.exists():
        os.remove(p)
        return "File deleted successfully!"

    return "File not found!"


def rename_file(old_name, new_name):
    p = Path(old_name)

    if p.exists():
        p.rename(new_name)
        return "File renamed successfully!"

    return "File not found!"


# ---------------- FOLDER FUNCTIONS ---------------- #

def create_folder(folder_name):
    p = Path(folder_name)

    if p.exists():
        return "Folder already exists!"

    p.mkdir()
    return "Folder created successfully!"


def delete_folder(folder_name):
    p = Path(folder_name)

    if p.exists():
        shutil.rmtree(p)
        return "Folder deleted successfully!"

    return "Folder not found!"


def create_file_in_folder(folder_name, file_name, content):
    folder = Path(folder_name)

    if not folder.exists():
        folder.mkdir()

    file_path = folder / file_name

    with open(file_path, "w") as file:
        file.write(content)

    return "File created inside folder successfully!"


# ---------------- UI ---------------- #

menu = st.sidebar.selectbox(
    "Choose Operation",
    [
        "Create File",
        "Read File",
        "Update File",
        "Delete File",
        "Rename File",
        "Create Folder",
        "Delete Folder",
        "Create File In Folder"
    ]
)

# Create File
if menu == "Create File":
    st.subheader("Create File")

    file_name = st.text_input("Enter File Name")
    content = st.text_area("Enter File Content")

    if st.button("Create"):
        result = create_file(file_name, content)
        st.success(result)

# Read File
elif menu == "Read File":
    st.subheader("Read File")

    file_name = st.text_input("Enter File Name")

    if st.button("Read"):
        result = read_file(file_name)
        st.text(result)

# Update File
elif menu == "Update File":
    st.subheader("Update File")

    file_name = st.text_input("Enter File Name")
    content = st.text_area("Enter New Content")
    mode = st.radio("Update Mode", ["Overwrite", "Append"])

    if st.button("Update"):
        result = update_file(file_name, content, mode)
        st.success(result)

# Delete File
elif menu == "Delete File":
    st.subheader("Delete File")

    file_name = st.text_input("Enter File Name")

    if st.button("Delete"):
        result = delete_file(file_name)
        st.success(result)

# Rename File
elif menu == "Rename File":
    st.subheader("Rename File")

    old_name = st.text_input("Old File Name")
    new_name = st.text_input("New File Name")

    if st.button("Rename"):
        result = rename_file(old_name, new_name)
        st.success(result)

# Create Folder
elif menu == "Create Folder":
    st.subheader("Create Folder")

    folder_name = st.text_input("Enter Folder Name")

    if st.button("Create Folder"):
        result = create_folder(folder_name)
        st.success(result)

# Delete Folder
elif menu == "Delete Folder":
    st.subheader("Delete Folder")

    folder_name = st.text_input("Enter Folder Name")

    if st.button("Delete Folder"):
        result = delete_folder(folder_name)
        st.success(result)

# Create File in Folder
elif menu == "Create File In Folder":
    st.subheader("Create File In Folder")

    folder_name = st.text_input("Folder Name")
    file_name = st.text_input("File Name")
    content = st.text_area("File Content")

    if st.button("Create File"):
        result = create_file_in_folder(folder_name, file_name, content)
        st.success(result)
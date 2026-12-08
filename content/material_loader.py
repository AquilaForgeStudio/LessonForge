from util.path import appdata_path

MATERIALS_DIR = appdata_path("materials/")

def get_subjects() :
    if not MATERIALS_DIR.exists():
        return []

    subjects = []

    for folder in MATERIALS_DIR.iterdir() :
        if folder.is_dir():
            subjects.append(folder.name)

    return subjects

def get_grades(subject:str) :
    subject_dir = MATERIALS_DIR/subject

    if not subject_dir.exists():
        return []

    grades = []

    for folder in subject_dir.iterdir():
        if folder.is_dir():
            grades.append(folder.name)

    return grades

def get_units(subject: str, grade: str):
    grade_dir = MATERIALS_DIR / subject / grade

    if not grade_dir.exists():
        return []

    grades = []

    for folder in grade_dir.iterdir():
        if folder.is_dir():
            grades.append(folder.name)

    return grades

def get_lessons(subject: str, grade: str, unit:str):
    lesson_dir = MATERIALS_DIR / subject / grade / unit

    if not lesson_dir.exists():
        return []

    lessons = []

    for folder in lesson_dir.iterdir():
        if folder.is_dir():
            lessons.append(folder.name)

    return lessons

def get_materials(subject: str, grade: str, unit:str, lesson:str):
    material_dir = MATERIALS_DIR / subject / grade / unit / lesson

    if not material_dir.exists():
        return []

    materials = []

    for file in material_dir.iterdir():
        if file.is_file():
            materials.append(file.name)

    return materials
from notesbot.db.models import Priority


# TODO: добавить премиальные тг смайлики
LEXICON = {
    "start": "Приветствую! Это бот для хранения заметок, лично для тебя римуру) А ну еще гусь черт",
    "add_note_name": "1/3, введите название для заметки:",
    "add_note_text": "2/3, введите текст заметки:",
    "add_note_priority": "3/3, выберите приоритет для заметки:",
    "add_note_latest": (
        'Заметка успешно добавлена: \n\n'
        'Название: {name}\n'
        'Содержание: {text}\n'
        'Приоритет: {priority}'
    ),
    "empty_notes": "У вас пока нету заметок",
    "show_notes": "Ваши заметки:",
    "delete": "Заметка успешно удалена.",
}

def get_note_txt(name: str, priority: Priority, text: str) -> str:
    text = (
        f"Название: {name}\n"
        f"Приоритет: {priority}\n\n"
        f"Текст: {text}"
        )

    return text
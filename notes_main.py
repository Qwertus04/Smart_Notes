#начни тут создавать приложение с умными заметками
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QPushButton,QWidget,QApplication,QLabel,QVBoxLayout,QHBoxLayout,QTextEdit,QLineEdit,QListWidget,QInputDialog,QMessageBox
import json

#на случай если разрушится json файл(разкомментировать эти строчки,когда файл восстановится,закомментировать обратно)
#notes = {'Добро пожаловать':{'текст':'В этом приложении можно создавать заметки с тегами','теги':['умные заметки','инструкция']}}
#with open('notes_data.json','w',encoding = 'utf-8') as file:
    #json.dump(notes, file)

def show_note():
    name = listwidget1.selectedItems()[0].text()
    textedit1.setText(notes[name]['текст'])
    listwidget2.clear()
    listwidget2.addItems(notes[name]['теги'])

def add_note():
    note_name, ok = QInputDialog.getText(main_win, 'Добавить заметку', 'Название заметки:')
    if ok and note_name != '':
        notes[note_name] = {'текст' : '', 'теги' : []}
        listwidget1.addItem(note_name)
        listwidget2.addItems(notes[note_name]['теги'])

def del_note():
    if listwidget1.selectedItems():
        name = listwidget1.selectedItems()[0].text()#получение имени заметки из QListWidget
        del notes[name]
        with open('notes_data.json','w',encoding = 'utf-8') as file:
            json.dump(notes, file)
        textedit1.clear()
        listwidget1.clear()
        listwidget2.clear()
        listwidget1.addItems(notes)

def save_note():
    if listwidget1.selectedItems():
        plaintext = textedit1.toPlainText()
        name = listwidget1.selectedItems()[0].text()
        notes[name]['текст'] = plaintext
        with open('notes_data.json','w',encoding = 'utf-8') as file:
            json.dump(notes, file)
    else:
        message = QMessageBox()
        message.setText('Заметка для сохранения не выбрана')
        message.exec_()
    print(notes)

def add_tag():
    if listwidget1.selectedItems():
        tag = lineedit1.text()
        name = listwidget1.selectedItems()[0].text()
        if tag in notes[name]['теги']:
            print('Такой тег уже существует')
        else:
            notes[name]['теги'].append(tag)
            listwidget2.addItem(tag)
            lineedit1.clear()
            with open('notes_data.json','w',encoding = 'utf-8') as file:
                json.dump(notes, file)
    else:
        print('Заметка не выбрана')

def del_tag():
    if listwidget1.selectedItems():
        if listwidget2.selectedItems():
            name = listwidget1.selectedItems()[0].text()
            tag = listwidget2.selectedItems()[0].text()
            notes[name]['теги'].remove(tag)
            print(notes)
            listwidget1.clear()
            listwidget2.clear()
            with open('notes_data.json','w',encoding = 'utf-8') as file:
                json.dump(notes, file)
            listwidget1.addItems(notes)
            listwidget2.addItems(notes[name]['теги'])
        else:
            print('Тег для удаления не выбран')
    else:
        print('Заметка не выбрана')

def search_tag():
    if pushbutton6.text() == 'Искать заметки по тегу' and lineedit1.text():
        tag = lineedit1.text()
        notes_filtered = {} #тут будут заметки с выделенным тегом
        for note in notes:
            if tag in notes[note]['теги']:
                notes_filtered[note]=notes[note]
        pushbutton6.setText('Сбросить поиск')
        listwidget1.clear()
        listwidget2.clear()
        listwidget1.addItems(notes_filtered)
    elif pushbutton6.text() == 'Сбросить поиск':
        lineedit1.clear()
        listwidget1.clear()
        listwidget2.clear()
        textedit1.clear()
        listwidget1.addItems(notes)
        pushbutton6.setText('Искать заметки по тегу')
    else:
        print('Произошла непредвиденная ситуация')
    

app = QApplication([])
main_win = QWidget()
main_win.setWindowTitle('Умные заметки')
vbox1 = QVBoxLayout()#будет расп. QTextEdit
vbox2 = QVBoxLayout()#будут расп. горизонтали
hbox1 = QHBoxLayout()#главная гориз. линия на ней распологаем 2 вертикали
hbox2 = QHBoxLayout()#для QLabel
hbox3 = QHBoxLayout()#для QListWidget
hbox4 = QHBoxLayout()#для QPushButton(2 шт.)
hbox5 = QHBoxLayout()#для QPushButton
hbox6 = QHBoxLayout()#для QLabel
hbox7 = QHBoxLayout()#для QListWidget
hbox8 = QHBoxLayout()#для QLineEdit
hbox9 = QHBoxLayout()#для QPushButton(2 шт.)
hbox10 = QHBoxLayout()#для QPushButton
label1 = QLabel('Список заметок')
label2 = QLabel('Список тегов')
textedit1 = QTextEdit()
lineedit1 = QLineEdit()
lineedit1.setPlaceholderText('Введите тег')
listwidget1 = QListWidget()#виджет где хранятся заметки
listwidget2 = QListWidget()#виджет где хранятся теги
pushbutton1 = QPushButton('Создать заметку')
pushbutton2 = QPushButton('Удалить заметку')
pushbutton3 = QPushButton('Сохранить заметку')
pushbutton4 = QPushButton('Добавить к заметке')
pushbutton5 = QPushButton('Открепить от заметки')
pushbutton6 = QPushButton('Искать заметки по тегу')

vbox1.addWidget(textedit1)
hbox2.addWidget(label1)
hbox3.addWidget(listwidget1)
hbox4.addWidget(pushbutton1)
hbox4.addWidget(pushbutton2)
hbox5.addWidget(pushbutton3)
hbox6.addWidget(label2)
hbox7.addWidget(listwidget2)
hbox8.addWidget(lineedit1)
hbox9.addWidget(pushbutton4)
hbox9.addWidget(pushbutton5)
hbox10.addWidget(pushbutton6)

vbox2.addLayout(hbox2)
vbox2.addLayout(hbox3)
vbox2.addLayout(hbox4)
vbox2.addLayout(hbox5)
vbox2.addLayout(hbox6)
vbox2.addLayout(hbox7)
vbox2.addLayout(hbox8)
vbox2.addLayout(hbox9)
vbox2.addLayout(hbox10)

hbox1.addLayout(vbox1)
hbox1.addLayout(vbox2)

main_win.setLayout(hbox1)
with open('notes_data.json','r',encoding = 'utf-8') as file:
    notes = json.load(file)
    print(notes)
listwidget1.addItems(notes)

listwidget1.itemClicked.connect(show_note)
pushbutton1.clicked.connect(add_note)
pushbutton2.clicked.connect(del_note)
pushbutton3.clicked.connect(save_note)
pushbutton4.clicked.connect(add_tag)
pushbutton5.clicked.connect(del_tag)#произвести отладку тег не удаляется из списка тегов
pushbutton6.clicked.connect(search_tag)

main_win.show()
app.exec_()
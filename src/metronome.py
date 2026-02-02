import sys
import os
import sqlite3
import random
from PIL import Image
from PyQt5 import uic
from PyQt5 import QtCore, QtMultimedia
from PyQt5.QtCore import QUrl
from PyQt5 import QtWidgets
from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel, QTableWidgetItem
from PyQt5.QtWidgets import QInputDialog, QFileDialog, QMainWindow, QVBoxLayout, QWidget
from PyQt5.QtGui import QPainter, QColor, QPixmap
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
ROOT_DIR = BASE_DIR.parent
ASSETS_DIR = ROOT_DIR / "assets"
AUDIO_DIR = ASSETS_DIR / "audio"
IMAGES_DIR = ASSETS_DIR / "images"
UI_DIR = ROOT_DIR / "ui"
DATA_DIR = ROOT_DIR / "data"
LOGS_DIR = ROOT_DIR / "logs"
LOGS_DIR.mkdir(exist_ok=True)


class Window(QWidget):  # класс для открытия новой формы с картинкой
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout()
        self.setWindowTitle('Картинка метронома')
        self.pixmap = QPixmap(str(IMAGES_DIR / "metronome.jpg"))
        self.pixmap = self.pixmap.scaled(self.pixmap.width() // 2, self.pixmap.height() // 2)
        self.label = QLabel(self)
        self.label.move(300, 300)
        self.label.resize(300, 300)
        self.label.setPixmap(self.pixmap)
        layout.addWidget(self.label)
        self.setLayout(layout)
        

class MyWidget(QMainWindow):
    def __init__(self):
        super().__init__()
        self.w = None
        self.f = open(LOGS_DIR / "metronome.txt", "w", encoding="utf-8")
        uic.loadUi(str(UI_DIR / "metronome.ui"), self)
        self.setStyleSheet("background-color: rgb(161, 225, 229)")
        self.pushButton_pic.clicked.connect(self.forma)
        self.pushButton_changes.clicked.connect(self.changes)
        self.pushButton_changes.setStyleSheet("background-color: rgb(159, 145, 161)")
        self.pushButton_pic.setStyleSheet("background-color: rgb(159, 145, 161)")
        self.pushButton_start.setStyleSheet("background-color: rgb(14, 171, 105)")
        self.pushButton_stop.setStyleSheet("background-color: rgb(196, 14, 47)")
        self.playdv1.setStyleSheet("background-color: rgb(116, 200, 207)")
        self.playdv2.setStyleSheet("background-color: rgb(100, 173, 179)")
        self.playdv3.setStyleSheet("background-color: rgb(86, 149, 153)")
        self.playdv4.setStyleSheet("background-color: rgb(76, 131, 135)")
        self.playdv5.setStyleSheet("background-color: rgb(66, 114, 117)")
        self.playdv6.setStyleSheet("background-color: rgb(54, 99, 102)")
        self.playdv7.setStyleSheet("background-color: rgb(46, 86, 89)")
        self.playdv8.setStyleSheet("background-color: rgb(46, 79, 82)")
        self.pushButton_zaptable1.setStyleSheet("background-color: rgb(159, 145, 161)")
        self.pushButton_zaptable2.setStyleSheet("background-color: rgb(159, 145, 161)")
        self.pushButton_remtable1.setStyleSheet("background-color: rgb(159, 145, 161)")
        self.pushButton_remtable2.setStyleSheet("background-color: rgb(159, 145, 161)")
        self.lineEdit_zaptable1_name.setStyleSheet("background-color: rgb(159, 145, 161)")
        self.lineEdit_zaptable1_bmp.setStyleSheet("background-color: rgb(159, 145, 161)")
        self.lineEdit_zaptable1_des.setStyleSheet("background-color: rgb(159, 145, 161)")
        self.lineEdit_zaptable2_name.setStyleSheet("background-color: rgb(159, 145, 161)")
        self.lineEdit_zaptable2_size.setStyleSheet("background-color: rgb(159, 145, 161)")
        self.lineEdit_zaptable2_des.setStyleSheet("background-color: rgb(159, 145, 161)")
        self.pushButton_starttable1.setStyleSheet("background-color: rgb(159, 145, 161)")
        self.pushButton_stoptable1.setStyleSheet("background-color: rgb(159, 145, 161)")
        self.pushButton_starttable2.setStyleSheet("background-color: rgb(159, 145, 161)")
        self.pushButton_stoptable2.setStyleSheet("background-color: rgb(159, 145, 161)")
        self.pushButton_zadattemp.setStyleSheet("background-color: rgb(145, 160, 161)")
        self.pushButton_zadattempshow.setStyleSheet("background-color: rgb(145, 160, 161)")
        self.spinBox.setStyleSheet("background-color: rgb(145, 160, 161)")
        self.comboBoxsound.setStyleSheet("background-color: rgb(145, 160, 161)")
        self.comboBoxcolour.setStyleSheet("background-color: rgb(145, 160, 161)")
        self.comboBoxrazm.setStyleSheet("background-color: rgb(145, 160, 161)")
        self.pushButtondir.setStyleSheet("background-color: rgb(145, 160, 161)")
        self.comboBox_3.setStyleSheet("background-color: rgb(159, 145, 161)")
        self.comboBox_4.setStyleSheet("background-color: rgb(159, 145, 161)")
        self.pushButton_zaptable1.clicked.connect(self.zaptable1)
        self.pushButton_zaptable2.clicked.connect(self.zaptable2)
        self.pushButton_remtable1.clicked.connect(self.remtable1)
        self.pushButton_remtable2.clicked.connect(self.remtable2)
        self.setMouseTracking(True)
        self.pushButtondir.clicked.connect(self.diri)
        self.setWindowTitle('Метроном')
        self.comboBoxsound.addItems(['звук 1', 'звук 2', 'звук 3', 'звук 4', 'звук 5', 'звук 6', 'звук 7', 'звук 8'])
        self.comboBoxcolour.addItems(['без цвета', 'красный', 'белый', 'зелёный', 'синий', 'рандомный'])
        self.comboBoxrazm.addItems(['без размера', '2/4', '3/4', '4/4', '5/4', '3/8', '6/8'])
        self.do_paint_1 = self.do_paint_2 = False
        self.v1(AUDIO_DIR / "zv1.mp3")
        self.playdv1.clicked.connect(self.playerv1.play)
        self.v2(AUDIO_DIR / "zv2.mp3")
        self.playdv2.clicked.connect(self.playerv2.play)
        self.v3(AUDIO_DIR / "zv3.mp3")
        self.playdv3.clicked.connect(self.playerv3.play)
        self.v4(AUDIO_DIR / "zv4.mp3")
        self.playdv4.clicked.connect(self.playerv4.play)
        self.v5(AUDIO_DIR / "zv5.mp3")
        self.playdv5.clicked.connect(self.playerv5.play)
        self.v6(AUDIO_DIR / "zv6.mp3")
        self.playdv6.clicked.connect(self.playerv6.play)
        self.v7(AUDIO_DIR / "zv7.mp3")
        self.playdv7.clicked.connect(self.playerv7.play)
        self.v8(AUDIO_DIR / "zv8.mp3")
        self.playdv8.clicked.connect(self.playerv8.play)
        self.label_10.move(5000, 5000)
        self.pushButton_start.clicked.connect(self.func)
        self.pushButton_stop.clicked.connect(self.funcend)
        self.con = sqlite3.connect(str(DATA_DIR / "metronome.sqlite"))
        self.con2 = sqlite3.connect(str(DATA_DIR / "metronome_size.sqlite"))
        self.pushButton_starttable1.clicked.connect(self.update_result)
        self.tableWidget.itemChanged.connect(self.item_changed)
        self.pushButton_stoptable1.clicked.connect(self.save_results)
        self.modified = {}
        cur = self.con.cursor()
        result = cur.execute("""SELECT name FROM temp""").fetchall()
        self.comboBox_3.addItems([i[0] for i in result])
        self.titles = None
        self.pushButton_starttable2.clicked.connect(self.update_result_2)
        self.tableWidget_2.itemChanged.connect(self.item_changed_2)
        self.pushButton_stoptable2.clicked.connect(self.save_results_2)
        self.modified_2 = {}
        cur = self.con2.cursor()
        result = cur.execute("""SELECT name_size FROM sizes""").fetchall()
        self.comboBox_4.addItems([i[0] for i in sorted(result)])
        self.titles_2 = None
        self.pushButton_zadattempshow.clicked.connect(self.zadtempshow)
        self.pushButton_zadattemp.clicked.connect(self.zadattempstart)
        self.timer_zadtemp = QtCore.QTimer()
        self.timer_zadtemp.timeout.connect(self.zadTime)
        self.timer_zadtemp.start(100)
        self.zadtimeotv = []
        self.zadcount = self.count = self.count_time = self.razm = self.countdiri = 0
        self.s = ''
        self.paintdiri = self.zad = self.flag = self.work = False
        self.label_diri.setText("Дирижирование выключено")

    def changes(self):  # функция, для вывода текстового файла в приложение
        self.f.close()
        f = open(LOGS_DIR / "metronome.txt", "r", encoding="utf-8")
        re = f.readlines()
        for i in re:
            self.textEdit.append(i.strip())
        f.close()
        self.f = open(LOGS_DIR / "metronome.txt", "w", encoding="utf-8")
        
    def forma(self, checked):  # функция, для открытия новой формы с картинкой
        if self.w is None:
            self.w = Window()
        self.w.show()

    def diri(self):  # функция, для выключения/выклюяения дирижирования
        self.count = 0
        self.countdiri += 1
        if self.countdiri % 2 == 1:
            self.paintdiri = True
            self.label_diri.setText("Дирижирование включено")
            if self.work:
                self.func()
        else:
            self.paintdiri = False
            self.label_diri.setText("Дирижирование выключено")

    def zadtempshow(self):  # функция, срабатывающая при нажатии на кнопку для задачи собсвтенного темпа
        if self.zad:
            self.zad = self.flag = False
            res = self.count_time = self.zadcount = 0
            for i in self.zadtimeotv:
                res += i
            res = res // len(self.zadtimeotv)
            self.t = 600 // res
            self.label_12.setText('темп: ' + str(self.t) + ' BMP')
            self.spinBox.setValue(self.t)
            self.timer_zadtemp = QtCore.QTimer()
            self.timer_zadtemp.timeout.connect(self.zadTime)
            self.timer_zadtemp.start(100)
            self.zadtimeotv = []

    def zadattempstart(self):  # функция нахождения темпа при указании собственного темпа
        self.zad = True
        self.zadcount += 1
        if self.zadcount % 2 == 1:
            self.flag = True
        else:
            self.flag = False
            self.zadtimeotv.append(self.count_time)
            self.count_time = 0

    def zadTime(self):
        if self.flag:
            self.count_time += 1
        self.label_10.setText(str(self.count_time))

    def mouseMoveEvent(self, event): # функция, показывающая жанры темпа при наведении мышкой на разноцветный кружок
        if 265 <= event.x() <= 465 and 400 <= event.y() <= 600:
            cur = self.con.cursor()
            result = cur.execute("SELECT name FROM temp WHERE BMP=?",
                                (item_name := str(self.spinBox.text()), )).fetchall()
            if not result:
                self.statusBar().showMessage('Характеристики не нашлось')
                return
            else:
                result = ',  '.join([i[0] for i in result])
                self.statusBar().showMessage(f"{item_name} - {result}")

    def paintEvent(self, event):  # функция, срабатываящая при выключении цвета или дирижирования
        if self.do_paint_1:
            if self.count % 2 == 1:
                qp = QPainter()
                qp.begin(self)
                self.draw_eli(qp)
                qp.end()
            else:
                qp = QPainter()
                qp.begin(self)
                self.draw_eli_standart(qp)
                qp.end()
        if self.paintdiri:
            if self.razm == '2/4':
                if self.count % 2 == 1:
                    qp = QPainter()
                    qp.begin(self)
                    self.draw_line8(qp)
                    qp.end()
                    qp = QPainter()
                    qp.begin(self)
                    self.draw_line7(qp)
                    qp.end()                    
                else:
                    qp = QPainter()
                    qp.begin(self)
                    self.draw_line8(qp)
                    qp.end()
            elif self.razm == '3/4' or self.razm == '3/8':
                if self.count % 3 == 1:
                    qp = QPainter()
                    qp.begin(self)
                    self.draw_line4(qp)
                    qp.end()
                    qp = QPainter()
                    qp.begin(self)
                    self.draw_line1(qp)
                    qp.end()
                elif self.count % 3 == 2:
                    qp = QPainter()
                    qp.begin(self)
                    self.draw_line7(qp)
                    qp.end()
                    qp = QPainter()
                    qp.begin(self)
                    self.draw_line4(qp)
                    qp.end()
                    qp = QPainter()
                    qp.begin(self)
                    self.draw_line1(qp)
                    qp.end()                     
                else:
                    qp = QPainter()
                    qp.begin(self)
                    self.draw_line1(qp)
                    qp.end()
            elif self.razm == '4/4':
                if self.count % 4 == 1:
                    qp = QPainter()
                    qp.begin(self)
                    self.draw_line1(qp)
                    qp.end()
                    qp = QPainter()
                    qp.begin(self)
                    self.draw_line3(qp)
                    qp.end()                    
                elif self.count % 4 == 2:
                    qp = QPainter()
                    qp.begin(self)
                    self.draw_line3(qp)
                    qp.end()
                    qp = QPainter()
                    qp.begin(self)
                    self.draw_line4(qp)
                    qp.end()
                    qp = QPainter()
                    qp.begin(self)
                    self.draw_line1(qp)
                    qp.end() 
                elif self.count % 4 == 3:
                    qp = QPainter()
                    qp.begin(self)
                    self.draw_line7(qp)
                    qp.end()
                    qp = QPainter()
                    qp.begin(self)
                    self.draw_line4(qp)
                    qp.end()
                    qp = QPainter()
                    qp.begin(self)
                    self.draw_line1(qp)
                    qp.end()
                    qp = QPainter()
                    qp.begin(self)
                    self.draw_line3(qp)
                    qp.end()
                else:
                    qp = QPainter()
                    qp.begin(self)
                    self.draw_line1(qp)
                    qp.end()
            elif self.razm == '5/4':
                if self.count % 5 == 1:
                    qp = QPainter()
                    qp.begin(self)
                    self.draw_line1(qp)
                    qp.end()
                    qp = QPainter()
                    qp.begin(self)
                    self.draw_line2(qp)
                    qp.end()                    
                elif self.count % 5 == 2:
                    qp = QPainter()
                    qp.begin(self)
                    self.draw_line3(qp)
                    qp.end()
                    qp = QPainter()
                    qp.begin(self)
                    self.draw_line1(qp)
                    qp.end()
                    qp = QPainter()
                    qp.begin(self)
                    self.draw_line2(qp)
                    qp.end() 
                elif self.count % 5 == 3:
                    qp = QPainter()
                    qp.begin(self)
                    self.draw_line1(qp)
                    qp.end()
                    qp = QPainter()
                    qp.begin(self)
                    self.draw_line2(qp)
                    qp.end()
                    qp = QPainter()
                    qp.begin(self)
                    self.draw_line3(qp)
                    qp.end()
                    qp = QPainter()
                    qp.begin(self)
                    self.draw_line4(qp)
                    qp.end()
                elif self.count % 5 == 4:
                    qp = QPainter()
                    qp.begin(self)
                    self.draw_line1(qp)
                    qp.end()
                    qp = QPainter()
                    qp.begin(self)
                    self.draw_line2(qp)
                    qp.end()
                    qp = QPainter()
                    qp.begin(self)
                    self.draw_line3(qp)
                    qp.end()
                    qp = QPainter()
                    qp.begin(self)
                    self.draw_line4(qp)
                    qp.end()
                    qp = QPainter()
                    qp.begin(self)
                    self.draw_line7(qp)
                    qp.end()
                else:
                    qp = QPainter()
                    qp.begin(self)
                    self.draw_line1(qp)
                    qp.end()
            elif self.razm == '6/8':
                if self.count % 6 == 1:
                    qp = QPainter()
                    qp.begin(self)
                    self.draw_line1(qp)
                    qp.end()
                    qp = QPainter()
                    qp.begin(self)
                    self.draw_line2(qp)
                    qp.end()                    
                elif self.count % 6 == 2:
                    qp = QPainter()
                    qp.begin(self)
                    self.draw_line3(qp)
                    qp.end()
                    qp = QPainter()
                    qp.begin(self)
                    self.draw_line1(qp)
                    qp.end()
                    qp = QPainter()
                    qp.begin(self)
                    self.draw_line2(qp)
                    qp.end() 
                elif self.count % 6 == 3:
                    qp = QPainter()
                    qp.begin(self)
                    self.draw_line1(qp)
                    qp.end()
                    qp = QPainter()
                    qp.begin(self)
                    self.draw_line2(qp)
                    qp.end()
                    qp = QPainter()
                    qp.begin(self)
                    self.draw_line3(qp)
                    qp.end()
                    qp = QPainter()
                    qp.begin(self)
                    self.draw_line4(qp)
                    qp.end()
                elif self.count % 6 == 4:
                    qp = QPainter()
                    qp.begin(self)
                    self.draw_line1(qp)
                    qp.end()
                    qp = QPainter()
                    qp.begin(self)
                    self.draw_line2(qp)
                    qp.end()
                    qp = QPainter()
                    qp.begin(self)
                    self.draw_line3(qp)
                    qp.end()
                    qp = QPainter()
                    qp.begin(self)
                    self.draw_line4(qp)
                    qp.end()
                    qp = QPainter()
                    qp.begin(self)
                    self.draw_line6(qp)
                    qp.end()
                elif self.count % 6 == 5:
                    qp = QPainter()
                    qp.begin(self)
                    self.draw_line1(qp)
                    qp.end()
                    qp = QPainter()
                    qp.begin(self)
                    self.draw_line2(qp)
                    qp.end()
                    qp = QPainter()
                    qp.begin(self)
                    self.draw_line3(qp)
                    qp.end()
                    qp = QPainter()
                    qp.begin(self)
                    self.draw_line4(qp)
                    qp.end()
                    qp = QPainter()
                    qp.begin(self)
                    self.draw_line6(qp)
                    qp.end()
                    qp = QPainter()
                    qp.begin(self)
                    self.draw_line7(qp)
                    qp.end()                    
                else:
                    qp = QPainter()
                    qp.begin(self)
                    self.draw_line1(qp)
                    qp.end()            

    def paint_1(self):
        self.do_paint_1 = True
        self.count += 1
        self.repaint()

    def draw_line1(self, qp):  # функция, рисующая одну из линий для дирижирования
        qp.setBrush(QColor(self.colour[0], self.colour[1], self.colour[2]))
        qp.drawLine(680, 400, 680, 500)
        qp.setBrush(QColor(self.colour[0], self.colour[1], self.colour[2]))
        qp.drawLine(680, 500, 675, 495)
        qp.setBrush(QColor(self.colour[0], self.colour[1], self.colour[2]))
        qp.drawLine(680, 500, 685, 495)

    def draw_line2(self, qp):  # функция, рисующая одну из линий для дирижирования
        qp.setBrush(QColor(self.colour[0], self.colour[1], self.colour[2]))
        qp.drawLine(678, 400, 678, 500)
        qp.setBrush(QColor(self.colour[0], self.colour[1], self.colour[2]))
        qp.drawLine(678, 500, 673, 495)
        qp.setBrush(QColor(self.colour[0], self.colour[1], self.colour[2]))
        qp.drawLine(678, 500, 683, 495)

    def draw_line3(self, qp):  # функция, рисующая одну из линий для дирижирования
        qp.setBrush(QColor(self.colour[0], self.colour[1], self.colour[2]))
        qp.drawLine(680, 500, 580, 500)
        qp.setBrush(QColor(self.colour[0], self.colour[1], self.colour[2]))
        qp.drawLine(580, 500, 585, 495)
        qp.setBrush(QColor(self.colour[0], self.colour[1], self.colour[2]))
        qp.drawLine(580, 500, 585, 505)

    def draw_line4(self, qp):  # функция, рисующая одну из линий для дирижирования
        qp.setBrush(QColor(self.colour[0], self.colour[1], self.colour[2]))
        qp.drawLine(680, 500, 780, 500)
        qp.setBrush(QColor(self.colour[0], self.colour[1], self.colour[2]))
        qp.drawLine(780, 500, 775, 495)
        qp.setBrush(QColor(self.colour[0], self.colour[1], self.colour[2]))
        qp.drawLine(780, 500, 775, 505)

    def draw_line6(self, qp):  # функция, рисующая одну из линий для дирижирования
        qp.setBrush(QColor(self.colour[0], self.colour[1], self.colour[2]))
        qp.drawLine(680, 502, 780, 502)
        qp.setBrush(QColor(self.colour[0], self.colour[1], self.colour[2]))
        qp.drawLine(780, 502, 775, 497)
        qp.setBrush(QColor(self.colour[0], self.colour[1], self.colour[2]))
        qp.drawLine(780, 502, 775, 497)

    def draw_line7(self, qp):# функция, рисующая одну из линий для дирижирования
        qp.setBrush(QColor(self.colour[0], self.colour[1], self.colour[2]))
        qp.drawLine(780, 500, 680, 400)
        qp.setBrush(QColor(self.colour[0], self.colour[1], self.colour[2]))
        qp.drawLine(680, 400, 680, 405)
        qp.setBrush(QColor(self.colour[0], self.colour[1], self.colour[2]))
        qp.drawLine(680, 400, 685, 400)

    def draw_line8(self, qp):# функция, рисующая одну из линий для дирижирования
        qp.setBrush(QColor(self.colour[0], self.colour[1], self.colour[2]))
        qp.drawLine(682, 400, 782, 500)
        qp.setBrush(QColor(self.colour[0], self.colour[1], self.colour[2]))
        qp.drawLine(782, 500, 777, 500)
        qp.setBrush(QColor(self.colour[0], self.colour[1], self.colour[2]))
        qp.drawLine(782, 500, 782, 495)
        
    def draw_eli(self, qp):  # функция, рисующая разноцветный круг
        qp.setBrush(QColor(self.colour[0], self.colour[1], self.colour[2]))
        qp.drawEllipse(280, 400, 150, 150)

    def draw_eli_standart(self, qp):# функция, рисующая одну из линий для дирижирования
        qp.setBrush(QColor(100, 173, 179))
        qp.drawEllipse(280, 400, 150, 150)

    def update_result(self):  # функция для показа данных из базы данных 1
        cur = self.con.cursor()
        result = cur.execute("SELECT * FROM temp WHERE name=?",
                            (item_name := self.comboBox_3.currentText(), )).fetchall()
        self.tableWidget.setRowCount(len(result))
        self.tableWidget.setColumnCount(len(result[0]))
        self.titles = [description[0] for description in cur.description]
        self.tableWidget.setHorizontalHeaderLabels(self.titles)
        for i, elem in enumerate(result):
            for j, val in enumerate(elem):
                self.tableWidget.setItem(i, j, QTableWidgetItem(str(val)))
        self.modified = {}

    def item_changed(self, item):  # функция для изменения данных в базе данных 1
        self.modified[self.titles[item.column()]] = item.text()

    def save_results(self):  # функция для сохранений изменений в базе данных 1
        if self.modified:
            self.f.write(f'изменено значение - {self.comboBox_3.currentText()}' + '\n')
            cur = self.con.cursor()
            que = "UPDATE temp SET\n"
            que += ", ".join([f"{key}='{self.modified.get(key)}'"
                            for key in self.modified.keys()])
            que += "WHERE name = ?"
            cur.execute(que, (self.comboBox_3.currentText(),))
            self.con.commit()
            self.modified.clear() 
            result = cur.execute("""SELECT name FROM temp""").fetchall()
            self.comboBox_3.clear()
            self.comboBox_3.addItems([i[0] for i in sorted(result)])

    def zaptable1(self):  # функция для сохранений новых элементов в базе данных 1
        name = self.lineEdit_zaptable1_name.text()
        bmp = self.lineEdit_zaptable1_bmp.text()
        des = self.lineEdit_zaptable1_des.text()
        if name and bmp:
            self.f.write(f'добавлено значение - {name}' + '\n')
            cur = self.con.cursor()
            result = cur.execute("""SELECT name FROM temp""").fetchall()
            if name in [i[0] for i in result]:
                return
            cur.execute(f"INSERT INTO temp(name, BMP, description) VALUES('{name}', {int(bmp)}, '{des}')")
            self.con.commit()
            result = cur.execute("""SELECT name FROM temp""").fetchall()
            self.comboBox_3.clear()
            self.comboBox_3.addItems([i[0] for i in sorted(result)])

    def remtable1(self):  # функция для удаления элементов из базы данных 1
        name = self.lineEdit_zaptable1_name.text()
        bmp = self.lineEdit_zaptable1_bmp.text()
        if name and bmp:
            self.f.write(f'удалено значение - {name}' + '\n')
            cur = self.con.cursor()
            result = cur.execute("""SELECT name FROM temp""").fetchall()
            if name not in [i[0] for i in result]:
                return
            result = cur.execute("""SELECT BMP FROM temp""").fetchall()
            if int(bmp) not in [i[0] for i in result]:
                return
            cur.execute(f"DELETE from temp where name = '{name}' and BMP = '{bmp}'")
            self.con.commit()
            result = cur.execute("""SELECT name FROM temp""").fetchall()
            self.comboBox_3.clear()
            self.comboBox_3.addItems([i[0] for i in sorted(result)])             
            
    def update_result_2(self):  # функция для показа данных из базы данных 1
        cur = self.con2.cursor()
        result = cur.execute("SELECT * FROM sizes WHERE name_size=?",
                            (item_name := self.comboBox_4.currentText(), )).fetchall()
        if not result:
            return
        self.tableWidget_2.setRowCount(len(result))
        self.tableWidget_2.setColumnCount(len(result[0]))
        self.titles_2 = [description[0] for description in cur.description]
        self.tableWidget_2.setHorizontalHeaderLabels(self.titles_2)
        for i, elem in enumerate(result):
            for j, val in enumerate(elem):
                self.tableWidget_2.setItem(i, j, QTableWidgetItem(str(val)))
        self.modified_2 = {}

    def item_changed_2(self, item):  # функция для изменения данных в базе данных 1
        self.modified_2[self.titles_2[item.column()]] = item.text()

    def save_results_2(self):  # функция для сохранений изменений в базе данных 1
        if self.modified_2:
            self.f.write(f'изменено значение - {self.comboBox_4.currentText()}' + '\n')
            cur = self.con2.cursor()
            que = "UPDATE sizes SET\n"
            que += ", ".join([f"{key}='{self.modified_2.get(key)}'"
                            for key in self.modified_2.keys()])
            que += "WHERE name_size = ?"
            cur.execute(que, (self.comboBox_4.currentText(),))
            self.con2.commit()
            self.modified_2.clear()
            result = cur.execute("""SELECT name_size FROM sizes""").fetchall()
            self.comboBox_4.clear()
            self.comboBox_4.addItems([i[0] for i in sorted(result)])

    def zaptable2(self):  # функция для сохранений новых элементов в базе данных 2
        name = self.lineEdit_zaptable2_name.text()
        size = self.lineEdit_zaptable2_size.text()
        des = self.lineEdit_zaptable2_des.text()
        if name and size:
            self.f.write(f'добавлено значение - {name}' + '\n')
            cur = self.con2.cursor()
            result = cur.execute("""SELECT name_size FROM sizes""").fetchall()
            if name in [i[0] for i in result]:
                return            
            cur.execute(f"INSERT INTO sizes(name_size, size, description) VALUES('{name}', '{size}', '{des}')")
            self.con.commit()
            result = cur.execute("""SELECT name_size FROM sizes""").fetchall()
            self.comboBox_4.clear()
            self.comboBox_4.addItems([i[0] for i in sorted(result)])

    def remtable2(self):  # функция для удаления элементов из базы данных 2
        name = self.lineEdit_zaptable2_name.text()
        size = self.lineEdit_zaptable2_size.text()
        if name and size:
            self.f.write(f'удалено значение - {name}' + '\n')
            cur = self.con2.cursor()
            result = cur.execute("""SELECT name_size FROM sizes""").fetchall()
            if name not in [i[0] for i in result]:
                return
            result = cur.execute("""SELECT size FROM sizes""").fetchall()
            if size not in [i[0] for i in result]:
                return
            cur.execute(f"DELETE from sizes where name_size = '{name}' and size = '{size}'")
            self.con2.commit()
            result = cur.execute("""SELECT name_size FROM sizes""").fetchall()
            self.comboBox_4.clear()
            self.comboBox_4.addItems([i[0] for i in sorted(result)])

    def func(self):  # функция для начала работы метронома
        if self.work:
            self.count = 0
        self.work = True
        self.t = int(self.spinBox.text())
        self.s = str(self.comboBoxsound.currentText())
        z = str(self.comboBoxcolour.currentText())
        self.razm = str(self.comboBoxrazm.currentText())
        self.label_12.setText('темп: ' + str(self.t) + ' BMP')
        # выбор цвета
        if z == 'красный':
            self.colour = (163, 2, 12)
        elif z == 'зелёный':
            self.colour = (8, 117, 65)
        elif z == 'белый':
            self.colour = (255, 255, 255)
        elif z == 'синий':
            self.colour = (9, 92, 171)
        elif z == 'без цвета':
            self.colour = (100, 173, 179)
        elif z == 'рандомный':
            self.colour = (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))
        self.timer = QtCore.QTimer()
        self.timer_col = QtCore.QTimer()
        # выбор звука
        if self.s == 'звук 1':
            self.sound = self.playerv1
        elif self.s == 'звук 2':
            self.sound = self.playerv2
        elif self.s == 'звук 3':
            self.sound = self.playerv3
        elif self.s == 'звук 4':
            self.sound = self.playerv4
        elif self.s == 'звук 5':
            self.sound = self.playerv5
        elif self.s == 'звук 6':
            self.sound = self.playerv6
        elif self.s == 'звук 7':
            self.sound = self.playerv7
        elif self.s == 'звук 8':
            self.sound = self.playerv8
        self.timer.timeout.connect(self.sound.play)
        self.timer_col.timeout.connect(self.paint_1)
        bpm = float(self.t)          # темп (уд/мин)
        if bpm <= 0:
            return                  # или покажи QMessageBox, что темп должен быть > 0
        interval = max(1, int(round(60000 / bpm)))  # мс на удар

        self.timer.start(interval)
        self.timer_col.start(interval)
    def funcend(self):  # функция для окончания работы метронома
        if self.work:
            self.timer.stop()
            self.timer_col.stop()
            self.do_paint_1 = False
            self.work = False
            self.count = 0      

    # подключение звуков
    def v1(self, filename):
        media = QtCore.QUrl.fromLocalFile(str(filename))
        content = QtMultimedia.QMediaContent(media)
        self.playerv1 = QtMultimedia.QMediaPlayer()
        self.playerv1.setMedia(content)

    def v2(self, filename):
        media = QtCore.QUrl.fromLocalFile(str(filename))
        content = QtMultimedia.QMediaContent(media)
        self.playerv2 = QtMultimedia.QMediaPlayer()
        self.playerv2.setMedia(content)

    def v3(self, filename):
        media = QtCore.QUrl.fromLocalFile(str(filename))
        content = QtMultimedia.QMediaContent(media)
        self.playerv3 = QtMultimedia.QMediaPlayer()
        self.playerv3.setMedia(content)
        
    def v4(self, filename):
        media = QtCore.QUrl.fromLocalFile(str(filename))
        content = QtMultimedia.QMediaContent(media)
        self.playerv4 = QtMultimedia.QMediaPlayer()
        self.playerv4.setMedia(content)

    def v5(self, filename):
        media = QtCore.QUrl.fromLocalFile(str(filename))
        content = QtMultimedia.QMediaContent(media)
        self.playerv5 = QtMultimedia.QMediaPlayer()
        self.playerv5.setMedia(content)
        
    def v6(self, filename):
        media = QtCore.QUrl.fromLocalFile(str(filename))
        content = QtMultimedia.QMediaContent(media)
        self.playerv6 = QtMultimedia.QMediaPlayer()
        self.playerv6.setMedia(content)
        
    def v7(self, filename):
        media = QtCore.QUrl.fromLocalFile(str(filename))
        content = QtMultimedia.QMediaContent(media)
        self.playerv7 = QtMultimedia.QMediaPlayer()
        self.playerv7.setMedia(content)
        
    def v8(self, filename):
        media = QtCore.QUrl.fromLocalFile(str(filename))
        content = QtMultimedia.QMediaContent(media)
        self.playerv8 = QtMultimedia.QMediaPlayer()
        self.playerv8.setMedia(content)


app = QApplication(sys.argv)
ex = MyWidget()
ex.show()
sys.exit(app.exec_())

import os,datetime
from time import sleep
d='%Y-%m-%d'
n=datetime.datetime.now()
Date=n.strftime(d)
import random,threading,sys
try:import requests
except ModuleNotFoundError:os.system("pip install requests")
try:from uuid import uuid4
except ModuleNotFoundError:os.system("pip install uuid")
try:import webbrowser
except ModuleNotFoundError:os.system("pip install webbrowser")
try:
    from PyQt5 import QtWidgets,uic
    from PyQt5.QtWidgets import *
    from PyQt5.QtCore import *
    from PyQt5.QtGui import *
except ModuleNotFoundError:
    os.system("pip install PyQt5")
class MainApp(QtWidgets.QMainWindow):
    def __init__(self):
        global label1
        super(MainApp, self).__init__()
        uic.loadUi('unbanHelper.ui', self)
        self.form_style()
        self.Tab2a.setTabText(0,'Commercial')
        self.Tab2a.setTabText(1,'Po*n')
        self.Tab2a.setTabText(2,"Proxy's")
        self.Tab2a.setTabText(3,'Unban Commercial')
        self.Tab2a.setTabText(4,'Unban Po*n')
        self.Tab2a.setTabText(5,'info')
        self.tele1.clicked.connect(self.tele)
        self.tele2_button.clicked.connect(self.tele)
        self.tele1_2.clicked.connect(self.tele_joker)
        self.tele1_3.clicked.connect(self.tele)
        self.proxy_button.clicked.connect(self.open_proxy)
        self.download_proxy_button.clicked.connect(self.before_d_p)
        self.save_button.clicked.connect(self.Saveinfo)
        self.save_button_2.clicked.connect(self.Saveinfo_porn)
        self.start_button.clicked.connect(self.check_file)
        self.start_button_2.clicked.connect(self.check_file_porn)
        label1=QLabel(self)
        label1.move(229,116)
        self.text=pyqtSignal(str)
        #key=requests.get("https://keys.keys.keys.scan").text
        #if key=='auth':pass
        #elif key=='logout_all':QMessageBox.warning(self, "Error", "THE TOOL IS LOGOUT ALL USERS filza2 FOR INFO"),sleep(0.9),self.close()
        #else:QMessageBox.warning(self, "Error", f"Go To filza2 on Telegram TO GET MORE INFO !!")
    def form_style(self):
        self.setWindowTitle("Unban instagram github.com/filza2")
        self.setFixedSize(576,365)
        self.setWindowIcon(QIcon('FJTV.jpg'))
    def tele(self):webbrowser.open("https://github.com/filza2")
    def tele_joker(self):webbrowser.open('https://github.com/vv1ck')
    def Done_porn(self,count):
        try:
            self.lcdNumber_2.display(count)
            self.listWidget_4.addItem("Done Send\n")
        except RuntimeError:
            pass
    def error_send_porn(self,count):
        try:
            self.lcdNumber_2.display(count)
            self.listWidget_4.addItem('Error send\n')
        except RuntimeError:
            pass
    def error_proxy_porn(self,count):
        try:
            self.lcdNumber_2.display(count)
            self.listWidget_5.addItem("Bad proxy\n")
        except RuntimeError:
            pass
    def Done(self,count):
        try:
            self.lcdNumber.display(count)
            self.listWidget.addItem("Done Send\n")
        except RuntimeError:
            pass
    def error_send(self,count):
        try:
            self.lcdNumber.display(count)
            self.listWidget.addItem('Error send\n')
        except RuntimeError:
            pass
    def error_proxy(self,count):
        try:
            self.lcdNumber.display(count)
            self.listWidget_2.addItem("Bad proxy\n")
        except RuntimeError:
            pass
    def UNBAN_PORN(self):
        global email2,user2,name2,proxy2,mesg,mobile
        count=0
        coke=uuid4()
        proxyy=open(proxy2, 'r').read().splitlines()
        while True:
            proxylist = []
            for pro in proxyy:
                proxylist.append(pro)
                run = str(random.choice(proxylist))
            try:
                PROXY={"https://": run, "http://": run}
                url='https://help.instagram.com/ajax/help/contact/submit/page'
                headers={
                    'Host': 'help.instagram.com',
                    'Cookie': f'ig_did={coke}; datr=qGL-YIvpfxHEFrsUPlzAx_ET',
                    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/89.0.4389.90 Safari/537.36',
                    'Accept': '*/*',
                    'Accept-Language': 'en-US,en;q=0.5',
                    'Accept-Encoding': 'gzip, deflate',
                    'Referer': 'https://help.instagram.com/contact/606967319425038?helpref=page_content',
                    'Content-Type': 'application/x-www-form-urlencoded',
                    'X-Fb-Lsd': 'AVogRFZmHl8',
                    'Content-Length': '600',
                    'Origin': 'https://help.instagram.com',
                    'Sec-Fetch-Dest': 'empty',
                    'Sec-Fetch-Mode': 'cors',
                    'Sec-Fetch-Site': 'same-origin',
                    'Te': 'trailers',
                    'Connection': 'close'}
                data={
                    'jazoest': '2952',
                    'lsd': 'AVogRFZmHl8',
                    'name': name2,
                    'email': email2,
                    'instagram_username': user2,
                    'mobile_number': mobile,
                    'appeal_reason': mesg,
                    'support_form_id': '606967319425038',
                    'support_form_hidden_fields': '%7B%7D',
                    'support_form_fact_false_fields': '[]',
                    '__user': '0',
                    '__a': '1',
                    '__dynp': '7xe6Fo4OQ1PyUbFuC1swgE98nwgU6C7UW8xi642-7E2vwXx60kO4o3Bw5VCwjE3awbG782Cwooa81Vrzo5-0jx0Fwww6DwtU6e0D83mwaS0zE0I6aw',
                    '__csr': '',
                    '__req': '4',
                    '__hs': '18834.PHASED%3ADEFAULT.2.0.0.0',
                    'dpr': '1',
                    '__ccg': 'EXCELLENT',
                    '__rev': '1004156026',
                    '__s': 'lmrxlh%3Awvxb7u%3A5jgvbd',
                    '__hsip': '6989146654560684192-0',
                    '__comet_req': '0',
                    '__spin_r': '1004156026',
                    '__spin_b': 'trunk',
                    '__spin_t': '1627287514'}
                send=requests.post(url, headers=headers,data=data,proxies=PROXY)
                if send.status_code==200:
                    count+=1
                    th2=threading.Thread(target=self.Done_porn(count))
                    th2.start()
                elif send.status_code==429:
                    count+=1
                    th2=threading.Thread(target=self.error_proxy_porn(count))
                    th2.start()
                else:
                    count+=1
                    th2=threading.Thread(target=self.error_send_porn(count))
                    th2.start()
            except requests.exceptions.ConnectionError:
                count+=1
                th2=threading.Thread(target=self.error_proxy_porn(count))
                th2.start()
            except KeyboardInterrupt:
                pass
    def UNBAN(self):
        global email,user,name,proxy2
        coke=uuid4()
        count=0
        proxyy=open(proxy2,'r').read().splitlines()
        while True:
            proxylist=[]
            for pro in proxyy:
                proxylist.append(pro)
                run=str(random.choice(proxylist))
            try:
                PROXY={"https://": run, "http://": run}
                url='https://help.instagram.com/ajax/help/contact/submit/page'
                headers={
                    'Host': 'help.instagram.com',
                    'Cookie': f'ig_did={coke}; datr=qGL-YIvpfxHEFrsUPlzAx_ET',
                    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/89.0.4389.90 Safari/537.36',
                    'Accept': '*/*',
                    'Accept-Language': 'en-US,en;q=0.5',
                    'Accept-Encoding': 'gzip, deflate',
                    'Referer': 'https://help.instagram.com/contact/1652567838289083?helpref=page_contenthttps%3A%2F%2Fhelp.instagram.com%2Fcontact%2F1652567838289083%3Fhelpref%3Dpage_content',
                    'Content-Type': 'application/x-www-form-urlencoded',
                    'X-Fb-Lsd': 'AVogRFZmcBQ',
                    'Content-Length': '907',
                    'Origin': 'https://help.instagram.com',
                    'Sec-Fetch-Dest': 'empty',
                    'Sec-Fetch-Mode': 'cors',
                    'Sec-Fetch-Site': 'same-origin',
                    'Te': 'trailers',
                    'Connection': 'close'}
                data={
                    'jazoest': '2962',
                    'lsd': 'AVogRFZmcBQ',
                    'AccountType': 'Personal',
                    'name': name,
                    'Field1489970557888767': user,
                    'email': email,
                    'Field236858559849125_iso2_country_code': 'US',
                    'Field236858559849125': 'United States',
                    'support_form_id': '1652567838289083',
                    'support_form_hidden_fields': '',
                    'support_form_fact_false_fields': '[]',
                    '__user': '0',
                    '__a': '1',
                    '__dyn': '7xe6Fo4OQ1PyUbFuC1swgE98nwgU6C7UW8xi642-7E2vwXx60kO4o3Bw5VCwjE3awbG782Cwooa81Vrzo5-0jx0Fwww6DwtU6e0D83mwaS0zE0I6aw',
                    '__csr': '',
                    '__req': '8',
                    '__hs': '18834.PHASED%3ADEFAULT.2.0.0.0',
                    'dpr': '1',
                    '__ccg': 'EXCELLENT',
                    '__rev': '1004155990',
                    '__sp': '3Avux9hk3Ake5cat',
                    '__hsi': '6989132145561529136-0',
                    '__comet_req': '0',
                    '__spin_r': '1004155990',
                    '__spin_b': 'trunk',
                    '__spin_t': '1627284136'}
                send=requests.post(url, headers=headers, data=data, proxies=PROXY)
                if send.status_code==200:
                    count+=1
                    th2=threading.Thread(target=self.Done(count))
                    th2.start()
                elif send.status_code==429:
                    count+=1
                    th2=threading.Thread(target=self.error_proxy(count))
                    th2.start()
                else:
                    count+=1
                    th2=threading.Thread(target=self.error_send(count))
                    th2.start()
            except requests.exceptions.ConnectionError:
                count+=1
                th2=threading.Thread(target=self.error_proxy(count))
                th2.start()
            except KeyboardInterrupt:
                pass
    def TRT_porn(self):
        theards=[]
        for i in range(10):
            th1=threading.Thread(target=self.UNBAN_PORN)
            th1.start()
    def TRT(self):
        theards=[]
        for i in range(10):
            th1=threading.Thread(target=self.UNBAN)
            th1.start()
    def check_file_porn(self):
        try:
            global proxy2
            j=open(proxy2,"r")
            self.TRT_porn()
        except NameError:
            QMessageBox.warning(self, "Error", "Please Enter The Proxy File")
    def check_file(self):
        try:
            global proxy2
            j=open(proxy2,"r")
            self.TRT()
        except NameError:
            QMessageBox.warning(self, "Error", "Please Enter The Proxy File")
    def open_proxy(self):
        global proxy2
        options=QFileDialog.Options()
        options|=QFileDialog.DontUseNativeDialog
        proxy2,_=QFileDialog.getOpenFileName(self, "Save Proxy File", "","All Files (*);;Python Files (*.py)", options=options)
        if proxy2:
            proxy=open(proxy2,"r")
    def before_d_p(self):
        try:
            vaule=self.comboBox.currentText()
            try:
                if vaule=='GitHub File   - No Need for Vpn':
                    headers={
                        'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.9',
                        'accept-encoding': 'gzip, deflate, br',
                        'accept-language': 'en-US,en;q=0.9',
                        'if-none-match': 'W/"11cd2e7c01d9ff7aa4333364a5b0e80aeb825b0641fa17e4e5980b32bdf7be6d"',
                        'referer': 'https://github.com/ShiftyTR/Proxy-List/blob/master/https.txt',
                        'sec-ch-ua': '"Google Chrome";v="89", "Chromium";v="89", ";Not A Brand";v="99"',
                        'sec-ch-ua-mobile': '?0',
                        'sec-fetch-dest': 'document',
                        'sec-fetch-mode': 'navigate',
                        'sec-fetch-site': 'cross-site',
                        'sec-fetch-user': '?1',
                        'upgrade-insecure-requests': '1',
                        'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/89.0.4389.90 Safari/537.36'}
                    re=requests.get(f'https://raw.githubusercontent.com/ShiftyTR/Proxy-List/master/https.txt',headers=headers).text
                    headers_2={
                        'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.9',
                        'accept-encoding': 'gzip, deflate, br',
                        'accept-language': 'en-US,en;q=0.9',
                        'referer': 'https://github.com/ShiftyTR/Proxy-List/blob/master/http.txt',
                        'sec-ch-ua': '"Google Chrome";v="89", "Chromium";v="89", ";Not A Brand";v="99"',
                        'sec-ch-ua-mobile': '?0',
                        'sec-fetch-dest': 'document',
                        'sec-fetch-mode': 'navigate',
                        'sec-fetch-site': 'cross-site',
                        'sec-fetch-user': '?1',
                        'upgrade-insecure-requests': '1',
                        'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/89.0.4389.90 Safari/537.36'}
                    re_2=requests.get(f'https://raw.githubusercontent.com/ShiftyTR/Proxy-List/master/http.txt',headers=headers_2).text
                    for i in range(100):
                        sleep(0.080)
                        self.progressBar.setValue(i + 1)
                    with open('proxy.txt', 'w') as file:
                        file.write(re+re_2)
                    QMessageBox.warning(self, "UNban-INsta", "Done Downloading The proxy's Now Save It.")
                elif vaule=='Proxy Scrap  - Need Vpn':
                    req=requests.get(f'https://api.proxyscrape.com/v2/?request=getproxies&protocol=http&timeout=10000&country=all&ssl=all&anonymity=all').text
                    for i in range(100):
                        sleep(0.080)
                        self.progressBar.setValue(i + 1)
                    with open('proxy.txt', 'w') as file:
                        file.write(req)
            except requests.exceptions.ConnectionError:
                QMessageBox.warning(self, "Error", "Please Use a VPN To Download Proxy's From Proxy Scrap")
        except:
            QMessageBox.warning(self, "Error", "Error !!")
    def Saveinfo(self):
        global email,user,name
        try:
            email=self.lineEdit_3.text()
            if '@' in email:
                name=self.lineEdit.text()
                user=self.lineEdit_2.text()
                if name=='':
                    QMessageBox.warning(self, "Error", "Please Enter The Name")
                elif user=='':
                    QMessageBox.warning(self, "Error", "Please Enter The User")
                else:
                    self.listWidget_3.addItem(f"Welcome {name} press start After read Your Data here\nName: {name}\nUser: {user}\nEmail: {email}")
                    QMessageBox.warning(self, "UNban-INsta", "Done Saving")
            else:
                QMessageBox.warning(self, "Error", "Please Enter a valid Email")
        except:
            exit('Please Talk With The Developer: https://github.com/filza2')
    def Saveinfo_porn(self):
        global email2,user2,mobile,mesg,name2
        try:
            email2=self.lineEdit_7.text()
            if '@' in email2:
                name2=self.lineEdit_5.text()
                user2=self.lineEdit_9.text()
                mobile=self.lineEdit_8.text()
                mesg=self.lineEdit_6.text()
                if name2=='':
                    QMessageBox.warning(self, "Error", "Please Enter The Name")
                elif user2=='':
                    QMessageBox.warning(self, "Error", "Please Enter The User")
                elif mobile=='':
                    QMessageBox.warning(self, "Error", "Please Enter The Mobile Number")
                elif mesg=='':
                    QMessageBox.warning(self, "Error", "Please Enter The Message")
                else:
                    self.listWidget_6.addItem(f"Welcome {name2} press start After read Your Data here\nName: {name2}\nUser: {user2}\nEmail: {email2}\nPhone Number: {mobile}\nMessage: {mesg}")
                    QMessageBox.warning(self, "UNban-INsta", "Done Saving")
            else:
                QMessageBox.warning(self, "Error", "Please Enter a valid Email")
        except:
            exit('Please Talk With The Developer: https://github.com/filza2')
def main():
    app=QtWidgets.QApplication(sys.argv)
    window=MainApp()
    window.show()
    app.exec_()
if __name__ == '__main__':
    main()
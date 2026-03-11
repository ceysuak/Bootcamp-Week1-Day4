from task_manager import TaskManager
manager = TaskManager()
print("--------------MENU--------------")
print("1-Görev ekle\n2-Görevleri listele\n3- Görev sil\n 4-Kaydet ve çık")
while True:
    secim = input("Seçim: ")
    if secim == "1":
        gorev =str(input("görev adı: "))
        manager.add_task(gorev)
    elif secim =="2":
        print("seçiminiz 2:")
        manager.list_tasks()
    elif secim =="3":
         print("seçiminiz 3:")
         sil =int(input("silmek istediğiniz görev numarasını giriniz: ")) 
         manager.del_tasks(sil)
    else:
        print("seçiminiz 4: Çıkış Yapıldı.")
        print("--------------ÇIKIS--------------")
        manager.save_tasks()
        break
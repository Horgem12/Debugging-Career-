# Сценарий игры распологается в этом файле.

# Определение персонажей игры. Аргумент color окрашивает имя персонажа.

define e = Character("Эйлин")
image mish = Transform("mish.jpg", xysize=(1920, 1080))
image room = Transform("room.jpg", xysize=(1920, 1080))
image kitchen_afternoon = Transform("kitchen_afternoon.png", xysize=(1920, 1080))
image window = Transform("window.png", xysize=(1920, 1080))
default visited_kitchen = False
# Игра начинается здесь.
label start:

    # Показать фон. По умолчанию будет использовано изображение-заглушка,
    # но вы можете добавить файл с названием "bg room.png" или "bg room.jpg"
    # в папку images, чтобы показать его.
    stop music
    scene black with dissolve
    "Господи, голова то как болит"

    scene room_afternoon_light_off with Dissolve(0.8)
    pause 0.4

    scene black with Dissolve(0.3)
    pause 0.5

    scene room_afternoon_light_off with Dissolve(1.5)
    "Фух... вроде зрения хоть не лишилась"
    play sound "audio/iphone-sms.mp3"
    pause
    "Да кто там пишет мне с самого утра?!"
    "А, уже двенадцатый час..."
    "Ну не важно, потом гляну"
    menu:
        "Посмотреть сообщение":
            "Текст, если выбрали первый вариант."

        "Пойти на кухню":
            jump kitchen



    scene capture001

    # Показать спрайт персонажа. Будет использовано изображение-заглушка,
    # но вы можете заменить его, добавив файл с названием
    # "eileen happy.png" в папку images.

    show eileen happy

    # Эти операторы отображают реплики в диалоге.

    e "Вы создали новую игру на Ren'Py."

    e "Добавьте сюжет, изображения и музыку и покажите её миру!"

    # Этот оператор завершает игру.

    return
label kitchen:
    scene kitchen_afternoon with dissolve

    if visited_kitchen == False:
        "Есть хочу - ужас просто!"
        $ visited_kitchen = True

        menu:
            "Выглянуть в окно":
                scene window with dissolve
                "Красиво тут, совсем не хочу уезжать"
                play sound "audio/iphone-sms.mp3"
                pause
                "Надо было на беззвучный ставить."  
                
            "Открыть холодильник":
                scene 1000055934 with dissolve
                "Понятно..."
                "Ну, прорвемся, наверное"
                jump kitchen

    return 



  

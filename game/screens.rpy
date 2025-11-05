init offset = -1










style default:
    properties gui.text_properties()
    language gui.language

style input:
    properties gui.text_properties("input", accent=True)
    adjust_spacing False

style hyperlink_text:
    properties gui.text_properties("hyperlink", accent=True)
    hover_underline True

style gui_text:
    properties gui.text_properties("interface")


style button:
    properties gui.button_properties("button")

style button_text is gui_text:
    properties gui.text_properties("button")
    yalign 0.5


style label_text is gui_text:
    properties gui.text_properties("label", accent=True)

style prompt_text is gui_text:
    properties gui.text_properties("prompt")


style bar:
    ysize gui.bar_size
    left_bar Frame("gui/bar/left.png", gui.bar_borders, tile=gui.bar_tile)
    right_bar Frame("gui/bar/right.png", gui.bar_borders, tile=gui.bar_tile)

style vbar:
    xsize gui.bar_size
    top_bar Frame("gui/bar/top.png", gui.vbar_borders, tile=gui.bar_tile)
    bottom_bar Frame("gui/bar/bottom.png", gui.vbar_borders, tile=gui.bar_tile)

style scrollbar:
    ysize gui.scrollbar_size
    base_bar Frame("gui/scrollbar/horizontal_[prefix_]bar.png", gui.scrollbar_borders, tile=gui.scrollbar_tile)
    thumb Frame("gui/scrollbar/horizontal_[prefix_]thumb.png", gui.scrollbar_borders, tile=gui.scrollbar_tile)

style vscrollbar:
    xsize gui.scrollbar_size
    base_bar Frame("gui/scrollbar/vertical_[prefix_]bar.png", gui.vscrollbar_borders, tile=True)
    thumb Frame("gui/scrollbar/vertical_[prefix_]thumb.png",10, 0, yminimum=30)

style slider:
    ysize gui.slider_size
    base_bar Frame("gui/slider/horizontal_[prefix_]bar.png", gui.slider_borders, tile=gui.slider_tile)
    thumb "gui/slider/horizontal_[prefix_]thumb.png"

style vslider:
    xsize gui.slider_size
    base_bar Frame("gui/slider/vertical_[prefix_]bar.png", gui.vslider_borders, tile=gui.slider_tile)
    thumb "gui/slider/vertical_[prefix_]thumb.png"


style frame:
    padding gui.frame_borders.padding
    background Frame("gui/frame.png", gui.frame_borders, tile=gui.frame_tile)





















screen say(who, what):
    style_prefix "say"
    if chainremover == False:
        if persistent.saychainmotion:
            add "movingchains" at chainsholder1
            add "movingchains" at chainsholder2
        else:
            add "stillchains" at chainsholder1
            add "stillchains" at chainsholder2
    window at dialogue_pos:
        id "window"
        xoffset 25

        if who is not None:
            if who is not ren_name and who is not strade_name and who is not dream_name:
                window:
                    id "namebox"
                    style "namebox_mc"
                    text who.upper() id "who" style "who_mc" at who_pos_mc
            else:
                window:
                    id "namebox"
                    style "namebox"
                    text who.upper() id "who" at who_pos
        if len(what) >= 90:
            text what id "what" size 20
        else:
            text what id "what"
    add SideImage() xalign 1.0 yalign 1.0
    imagebutton idle "camerabutton" hover "camerabutton_hover" action Function(nouiscreenshot) alternate Screenshot() style "camerabutton"
    use dialogue_nav


init python:
    config.character_id_prefixes.append('namebox')

style window is default
style say_label is default
style say_dialogue is default
style say_thought is say_dialogue
style namebox is default
style namebox_label is say_label
style window:
    xalign 0.5
    yalign gui.textbox_yalign
    xsize 782
    ysize 187
    yoffset 5
    background Image("images/UI/dialogue_base.png", xalign=0.0, yalign=1.0)
style namebox:
    xpos gui.name_xpos
    xanchor gui.name_xalign
    xsize gui.namebox_width
    ypos gui.name_ypos
    ysize gui.namebox_height

    background Image("images/UI/who_base.png", xalign=0.5, yalign=1.0)
    padding gui.namebox_borders.padding
style namebox_mc is namebox:
    xpos 626
    ypos -36
style say_label:
    properties gui.text_properties("name", accent=True)
    xalign gui.name_xalign
    yalign 0.5
    size 35
style say_dialogue:
    properties gui.text_properties("dialogue")

    xpos gui.dialogue_xpos
    xsize gui.dialogue_width
    ypos gui.dialogue_ypos

    adjust_spacing False
    outlines [ (absolute(5), "#000", absolute(0), absolute(0)) ]
style camerabutton:
    xpos 960
    ypos 655











screen input(prompt):
    style_prefix "input"

    window:

        has vbox
        xanchor gui.dialogue_text_xalign
        xpos gui.dialogue_xpos
        xsize gui.dialogue_width
        ypos gui.dialogue_ypos

        text prompt style "input_prompt"
        input id "input"

style input_prompt is default

style input_prompt:
    xalign gui.dialogue_text_xalign
    properties gui.text_properties("input_prompt")

style input:
    xalign gui.dialogue_text_xalign
    xmaximum gui.dialogue_width










screen choice(items):
    style_prefix "choice"
    $ menuitemid = 1
    vbox at menuhider:
        for i in items:
            if menuitemid == 6:
                $ menuitemid = 2
            $ menuitempause = (menuitemid - 1) / 10
            if menuitemid == 1 or menuitemid == 3 or menuitemid == 5:
                $ menuitemoffset = -20
            else:
                $ menuitemoffset = 20
            if i.caption == "???":
                textbutton i.caption action NullAction() style ("menuoption" + str(menuitemid) + "semi") at menuitemtransform(menuitempause,menuitemoffset)
            else:
                textbutton i.caption action [Function(choicehistory, what=i.caption),i.action] style ("menuoption" + str(menuitemid)) at menuitemtransform(menuitempause,menuitemoffset)
            $ menuitemid += 1
    vbox at menu_savebuttonshower:
        textbutton "SAVE" action ShowMenu('save') alternate QuickSave(message='Quick save complete.', newest=True) style "choice_button_save" at choice_button_save_transform
    on "hide" action If(statbars,true=[Show("bar_HP"),Show("bar_sanity")])

style choice_vbox is vbox
style choice_button is button
style choice_button_text is button_text

style choice_vbox:
    xalign 0.5
    ypos 360
    yanchor 0.5
    spacing 5

style choice_button is default:
    properties gui.button_properties("choice_button")

style choice_button_text is default:
    properties gui.button_text_properties("choice_button")
    font "images/fonts/SpringPeace.ttf"
    hover_color "#33cc00"
    selected_color "#33cc00"
    size 30
    yoffset 12
style choice_button_insensitive_text is default:
    properties gui.button_text_properties("choice_button")
    font "images/fonts/SpringPeace.ttf"
    color "#fffc"
    size 30
    yoffset 12
style menuoption1 is choice_button:
    background "images/UI/choicebg_1.png"
    selected_hover_background "images/UI/choicebg_2.png"
style menuoption1semi is choice_button:
    background "images/UI/choicebg_1_semi.png"
style menuoption1_text is choice_button_text
style menuoption1semi_text is choice_button_insensitive_text
style menuoption2 is choice_button:
    background "images/UI/choicebg_2.png"
style menuoption2semi is choice_button:
    background "images/UI/choicebg_2_semi.png"
style menuoption2_text is choice_button_text
style menuoption2semi_text is choice_button_insensitive_text
style menuoption3 is choice_button:
    background "images/UI/choicebg_3.png"
style menuoption3semi is choice_button:
    background "images/UI/choicebg_3_semi.png"
style menuoption3_text is choice_button_text
style menuoption3semi_text is choice_button_insensitive_text
style menuoption4 is choice_button:
    background "images/UI/choicebg_4.png"
style menuoption4semi is choice_button:
    background "images/UI/choicebg_4_semi.png"
style menuoption4_text is choice_button_text
style menuoption4semi_text is choice_button_insensitive_text
style menuoption5 is choice_button:
    background "images/UI/choicebg_5.png"
style menuoption5semi is choice_button:
    background "images/UI/choicebg_5_semi.png"
style menuoption5_text is choice_button_text
style menuoption5semi_text is choice_button_insensitive_text
style choice_button_save:
    background "images/UI/button_choicesave.png"
    hover_background "images/UI/button_choicesave_hover.png"
    xysize (264, 125)
style choice_button_save_text:
    font "images/fonts/SpringPeace.ttf"
    hover_color "#33cc00"
    selected_color "#33cc00"
    size 45
    yoffset 40
    xoffset 125









screen navigation():
    modal True
    hbox:
        style_prefix "menunavigation"

        xpos 160
        ypos 0
        yalign 0.0
        spacing 14

        if not main_menu:
            textbutton _("SAVE") action ShowMenu("save")
        textbutton _("LOAD") action ShowMenu("load")
        textbutton _("PREFERENCES") action ShowMenu("preferences")
        if _in_replay:
            textbutton _("END REPLAY") action EndReplay(confirm=True)
        elif not main_menu:
            textbutton _("SCRIPT") action ShowMenu("history")
        textbutton _("COLLECTIBLES") action ShowMenu("unlockables")
        textbutton _("CREDITS") action ShowMenu("credits")
        textbutton _("WARNINGS") action ShowMenu("warnings")
        if not main_menu:
            textbutton _("HELP") action ShowMenu("help")
            textbutton _("START MENU") action MainMenu()
        if renpy.variant("pc"):
            textbutton _("QUIT") action Quit(confirm=not main_menu)
default focus_list = [1, 1, 2, 3, 4, 5, 6, 7, 7]
default current_focused_bttn = 2
screen mainmenu_navigation():

    vbox:
        style_prefix "navigation"

        xpos gui.navigation_xpos
        yalign 0.5

        hbox at navsexy1:
            textbutton _("NEW GAME") action Start() id "1"
        hbox at navsexy2:
            textbutton _("LOAD") action ShowMenu("load") id "2"
        hbox at navsexy3:
            textbutton _("PREFERENCES") action ShowMenu("preferences") id "3"
        hbox at navsexy4:
            textbutton _("COLLECTIBLES") action ShowMenu("unlockables") id "4"
        hbox at navsexy5:
            textbutton _("CREDITS") action ShowMenu("credits") id "5"
        hbox at navsexy6:
            textbutton _("WARNINGS") action ShowMenu("warnings") id "6"
        if renpy.variant("pc"):
            hbox at navsexy7:
                textbutton _("QUIT") action Quit(confirm=not main_menu) id "7"
    key "focus_down" action [SetVariable("current_focused_bttn", focus_list[current_focused_bttn + 1]),Function(renpy.set_focus, "main_menu", str(current_focused_bttn + 1))]
    key "focus_up" action [SetVariable("current_focused_bttn", focus_list[current_focused_bttn - 1]),Function(renpy.set_focus, "main_menu", str(current_focused_bttn - 1))]
screen mainmenu_navigation_transition():
    fixed at navigation_tilter:
        vbox:
            style_prefix "navigation"

            xpos gui.navigation_xpos
            yalign 0.5

            hbox at navunsexy1:
                textbutton _("NEW GAME") action NullAction() style "hoverlock"
            hbox at navunsexy2:
                textbutton _("LOAD") action NullAction()
            hbox at navunsexy3:
                textbutton _("PREFERENCES") action NullAction()
            hbox at navunsexy4:
                textbutton _("COLLECTIBLES") action NullAction()
            hbox at navunsexy5:
                textbutton _("CREDITS") action NullAction()
            hbox at navunsexy6:
                textbutton _("WARNINGS") action NullAction()
            if renpy.variant("pc"):
                hbox at navunsexy7:
                    textbutton _("QUIT") action NullAction()

style navigation_button is gui_button
style navigation_button_text is gui_button_text

style navigation_button:
    size_group "navigation"
    properties gui.button_properties("navigation_button")
    ysize 45

style navigation_button_text:
    properties gui.button_text_properties("navigation_button")
    size 40
    color "#808080"
    hover_color "#33cc00"
    selected_color "#33cc00"
style hoverlock is navigation_button
style hoverlock_text is navigation_button_text:
    color "#33cc00"
style menunavigation_button is gui_button
style menunavigation_button_text is gui_button_text

style menunavigation_button:
    ysize 78
    selected_background Frame("images/UI/navbutton_selectedbg.png", 31, 0)

style menunavigation_button_text:
    properties gui.button_text_properties("navigation_button")
    size 40
    color "#666"
    hover_color "#FFF"
    selected_color "#33cc00"
    font "images/fonts/BravoSC.otf"
    selected_font "images/fonts/BravoSCT.otf"
style menunavigation_button_selected is menunavigation_button:
    ysize 78
    background Frame("images/UI/navbutton_selectedbg.png", 31, 0)

style menunavigation_button_selected_text is menunavigation_button_text:
    properties gui.button_text_properties("navigation_button")
    size 40
    color "#33cc00"
    font "images/fonts/BravoSCT.otf"






screen main_menu():
    tag menu



    add "pitchblack"
    if persistent.achievementnumber >= 28:
        add "startmenu_puddle"
    add "startmenu_knifegreen"
    add "startmenu_shine"
    add "startmenu_knifegreen_over"
    add "startmenu_basetexture"
    if persistent.achievementnumber >= 28:
        add "startmenu_cutout_bloody"
    else:
        add "startmenu_cutout"
    if len(persistent.endings) >= 21:
        add "reward_diamond" at reward_diamond_location
    text "YOU KILL ME EVERY TIME":
        style "main_menu_title1shadow"
    text "YOU KILL ME EVERY TIME":
        style "main_menu_title1"
    text ": STRADE":
        style "main_menu_title2shadow"
    text ": STRADE":
        style "main_menu_title2"

    fixed at navigation_tilter:
        use mainmenu_navigation

    vbox:
        style "main_menu_vbox"
        text "Version [config.version]":
            style "main_menu_version"
    if len(renpy.list_saved_games()) >= 1:
        on "show" action Function(renpy.set_focus, "main_menu", str(current_focused_bttn))
    else:
        on "show" action Function(renpy.set_focus, "main_menu", "1")
style main_menu_vbox is vbox
style main_menu_text is gui_text
style main_menu_title is main_menu_text
style main_menu_version is main_menu_text

style main_menu_vbox:
    xalign 1.0
    xoffset -10
    xmaximum 800
    yalign 1.0
    yoffset -10

style main_menu_text:
    properties gui.text_properties("main_menu", accent=True)

style main_menu_title:
    properties gui.text_properties("title")
    font "images/fonts/spectrashell.otf"

style main_menu_version:
    properties gui.text_properties("version")
    color "#333"
style main_menu_titles:
    yanchor 0
    xanchor 0
    size 100
    font "images/fonts/spectrashell.otf"
style main_menu_title1 is main_menu_titles:
    xpos 300
    ypos 10
    color "#808080"
style main_menu_title1shadow is main_menu_titles:
    xpos 300
    ypos 17
    color "#000"
style main_menu_title2 is main_menu_titles:
    xpos 995
    ypos 10
    color "#33cc00"
style main_menu_title2shadow is main_menu_titles:
    xpos 995
    ypos 17
    color "#000"










screen game_menu(title, scroll=None, yinitial=0.0):

    style_prefix "game_menu"
    modal True

    imagebutton idle "pitchblack" action NullAction() style "shield"
    add gui.game_menu_background

    frame:
        modal True
        if renpy.get_screen("load") or renpy.get_screen("save"):
            style "game_menu_saveload_bg"
        else:
            style "game_menu_outer_frame"

        hbox:
            frame:
                modal True
                if renpy.get_screen("history") or renpy.get_screen("credits") or renpy.get_screen("help") or renpy.get_screen("translations"):
                    style "game_menu_content_frame_scroll"
                else:
                    style "game_menu_content_frame"

                if scroll == "viewport":

                    viewport:
                        yinitial yinitial
                        scrollbars "vertical"
                        mousewheel True
                        draggable True
                        pagekeys True

                        side_yfill True

                        has vbox
                        transclude

                elif scroll == "vpgrid":

                    vpgrid:
                        cols 1
                        yinitial yinitial

                        scrollbars "vertical"
                        mousewheel True
                        draggable True
                        pagekeys True

                        side_yfill True

                        transclude

                else:

                    transclude

    use navigation

    textbutton _("RETURN"):
        style "return_button"

        action Return()

    if main_menu:
        key "game_menu" action ShowMenu("main_menu")

style shield:
    xsize 50000
    ysize 50000
    yalign 0.5
    xalign 0.5
style game_menu_outer_frame is empty
style game_menu_navigation_frame is empty
style game_menu_content_frame is empty
style game_menu_viewport is gui_viewport
style game_menu_side is gui_side
style game_menu_scrollbar is gui_vscrollbar

style game_menu_label is gui_label
style game_menu_label_text is gui_label_text

style return_button is navigation_button
style return_button_text is navigation_button_text

style game_menu_outer_frame:
    top_padding 86
style game_menu_content_frame:
    left_margin 0
    right_margin 0
style game_menu_content_frame_scroll is game_menu_content_frame:
    right_margin 20
    left_margin 20
    background "GUI/scrollbar/vertical_background.png"
style game_menu_viewport:
    xsize 1240
style game_menu_vscrollbar:
    unscrollable gui.unscrollable
style game_menu_side:
    spacing 10
style return_button:
    xpos 25
    yalign 0.0
    ysize 78
    background "images/UI/returnarrow.png"
    hover_background "images/UI/returnarrow_hover.png"
style return_button_text:
    color "#666"
    hover_color "#FFF"
style game_menu_saveload_bg is game_menu_outer_frame:
    background "images/UI/slot_bg.png"
    bottom_padding 20








screen about():
    tag menu





    use game_menu(_("About"), scroll="viewport"):

        style_prefix "about"

        vbox:

            label "[config.name!t]"
            text _("Version [config.version!t]\n")


            if gui.about:
                text "[gui.about!t]\n"

            text _("Made with {a=https://www.renpy.org/}Ren'Py{/a} [renpy.version_only].\n\n[renpy.license!t]")


style about_label is gui_label
style about_label_text is gui_label_text
style about_text is gui_text

style about_label_text:
    size gui.label_text_size











screen save():
    tag menu


    use file_slots(_("Save"))

screen load():
    tag menu


    use file_slots(_("Load"))


screen file_slots(title):

    default page_name_value = FilePageNameInputValue(pattern=_("Page {}"), auto=_("Automatic saves"), quick=_("Quick saves"))

    use game_menu(title):

        fixed:


            order_reverse True


            button:
                style "page_label"

                key_events True
                xalign 0.5
                action page_name_value.Toggle()

                input:
                    style "page_label_text"
                    value page_name_value


            grid gui.file_slot_cols gui.file_slot_rows:
                style_prefix "slot"

                xalign 0.5
                yalign 0.5

                xspacing 10

                for i in range(gui.file_slot_cols * gui.file_slot_rows):

                    $ slot = i + 1
                    $ realfilename = persistent._file_page + "-" + str(slot)

                    button:
                        if FileTime(slot, format=_("{#file_time}%A, %B %d %Y, %H:%M"), empty=_("empty slot")) == "empty slot":
                            style "savebuttonempty"
                        else:
                            if renpy.get_screen("load"):
                                style "loadbutton"
                            else:
                                style "savebutton"
                        action FileAction(slot)

                        vbox:

                            add FileScreenshot(slot) xalign 0.5
                            null height 7
                            text FileTime(slot, format=_("{#file_time}%A, %B %d %Y, %H:%M"), empty=_("empty slot")):
                                style "slot_time_text"
                            text FileSaveName(slot):
                                style "slot_name_text"

                            if FileTime(slot, format=_("{#file_time}%A, %B %d %Y, %H:%M"), empty=_("empty slot")) != "empty slot":
                                imagebutton auto "images/UI/savedelete_%s.png" action FileDelete(slot):
                                    style "slot_delete_button"
                            else:
                                null height 30:
                                    ypos -215
                                    xpos 240

                            key "save_delete" action Function(customfiledelete,x=realfilename)


            hbox:
                style_prefix "page"

                xalign 0.5
                yalign 1.0

                spacing gui.page_spacing

                textbutton _("<") action FilePagePrevious()

                if config.has_autosave:
                    textbutton _("{#auto_page}A") action FilePage("auto")

                if config.has_quicksave:
                    textbutton _("{#quick_page}Q") action FilePage("quick")


                for page in range(1, 21):
                    textbutton "[page]" action FilePage(page)

                textbutton _(">") action FilePageNext()

    if not persistent.tutorialid1:
        timer 0.5 action Show('tutorial',message="You can {color=#33cc00}click on the page title{/color} in the saving and\nloading screen to enter a custom title for a page of saves.",xplacement=690,yplacement=55,tutorialid="tutorialid1")
        on "replaced" action Hide("tutorial")

style page_label is gui_label
style page_label_text is gui_label_text
style page_button is gui_button
style page_button_text is gui_button_text
style slot_button is gui_button
style savebutton is gui_button:
    padding (10,0,10,0)
    hover_foreground "images/UI/slotbutton_overwrite.png"
    yoffset 17
style loadbutton is gui_button:
    padding (10,0,10,0)
    hover_foreground "images/UI/slotbutton_load.png"
    yoffset 17
style savebuttonempty is gui_button:
    padding (10,0,10,0)
    hover_background "images/UI/slotbutton_add.png"
    yoffset 17
style slot_button_text is gui_button_text
style slot_time_text is slot_button_text:
    size 15
style slot_name_text is slot_button_text:
    size 20
style page_label:
    top_padding 20
style page_label_text:
    text_align 0.5
    layout "subtitle"
    color "#fff"
    hover_color gui.hover_color
style page_button:
    properties gui.button_properties("page_button")
style page_button_text:
    size 40
    properties gui.button_text_properties("page_button")
style slot_button:
    properties gui.button_properties("slot_button")
style slot_button_text:
    properties gui.button_text_properties("slot_button")
style slot_delete_button:
    ypos -215
    xpos 240








screen preferences():
    tag menu


    use game_menu(_("Preferences"), scroll="viewport"):
        null height 30
        vbox:
            xfill True
            hbox:
                box_wrap True
                xalign 0.5
                spacing 50

                vbox:
                    style_prefix "radio"
                    spacing 4
                    if renpy.variant("pc") or renpy.variant("web"):
                        window:
                            style "prefbg"
                            has hbox
                            label _("Display")
                            textbutton _("Window") action Preference("display", "window")
                            textbutton _("Fullscreen") action Preference("display", "fullscreen")
                    window:
                        style "prefbg"
                        has hbox
                        label _("Sexual Content")
                        textbutton _("Sexual Art and Text") action SetVariable("sexcontent", 1)
                        textbutton _("Sexual Text Only") action SetVariable("sexcontent", 2)
                        textbutton _("No Sexual Content") action SetVariable("sexcontent", 3)
                    window:
                        style "prefbg"
                        has hbox
                        label _("Timed 'Struggle' Events")
                        textbutton _("Easy") action (SetVariable("persistent.timermenus", True), SetVariable("persistent.timermenudiff", "Easy")) selected (persistent.timermenus == True and persistent.timermenudiff == "Easy") style "prefsmaller"
                        textbutton _("Normal") action (SetVariable("persistent.timermenus", True), SetVariable("persistent.timermenudiff", "Normal")) selected (persistent.timermenus == True and persistent.timermenudiff == "Normal") style "prefsmaller"
                        textbutton _("Hard") action (SetVariable("persistent.timermenus", True), SetVariable("persistent.timermenudiff", "Hard")) selected (persistent.timermenus == True and persistent.timermenudiff == "Hard") style "prefsmaller"
                        textbutton _("Use Choices Instead") action SetVariable("persistent.timermenus", False)
                    window:
                        style "prefbg"
                        has hbox
                        label _("Moving Chains")
                        textbutton _("Moving Chains On") action SetVariable("persistent.saychainmotion", True)
                        textbutton _("Make Them Stop") action SetVariable("persistent.saychainmotion", False)
                    window:
                        style "prefbg"
                        has hbox
                        label _("Skip")
                        textbutton _("Unseen Text") action Preference("skip", "toggle")
                        textbutton _("After Choices") action Preference("after choices", "toggle")
                        textbutton _("Transitions") action InvertSelected(Preference("transitions", "toggle"))
                    window:
                        style "prefbg"
                        has hbox
                        style_prefix "prefex"
                        label _("Tutorial Mode")
                        textbutton _("Restart Tutorial Mode") action [Function(tutorial_on), Notify("Tutorial has been resurected!")]
                        textbutton _("Turn Off Tutorial Mode") action [Function(tutorial_off), Notify("Tutorial has been killed!")]
            null height 30
            hbox:
                style_prefix "slider"
                box_wrap True
                xalign 0.5

                vbox:
                    null height 60
                    xsize 300
                    textbutton _("WIPE ALL PROGRESS") action Confirm("Are you sure?\nThis will destroy all progress, save files, screenshots, achievements, collectibles,\nand restore your game to a fully clean slate.\n\nIF YOU ARE ON STEAM: This will also remove your achievements on your Steam account!", yes=Confirm("Are you REALLY sure? This will {color=#33cc00}delete everything{/color} and make your game like brand new.", yes=Function(destroy_progress))) style "gamewipe_button"
                null width 50
                vbox:

                    if config.has_music:
                        label _("Music Volume")

                        hbox:
                            bar value Preference("music volume")

                    if config.has_sound:

                        label _("Sound Effect Volume")

                        hbox:
                            bar value Preference("sound volume")

                            if config.sample_sound:
                                textbutton _("Test") action Play("sound", config.sample_sound)


                    if config.has_music or config.has_sound or config.has_voice:
                        null height gui.pref_spacing

                        textbutton _("Mute All"):
                            action Preference("all mute", "toggle")
                            style "mute_all_button"


style pref_label is gui_label
style pref_label_text is gui_label_text
style pref_vbox is vbox

style radio_label is pref_label
style radio_label_text is pref_label_text
style radio_button is gui_button
style radio_button_text is gui_button_text
style radio_vbox is pref_vbox

style check_label is pref_label
style check_label_text is pref_label_text
style check_button is gui_button
style check_button_text is gui_button_text
style check_vbox is pref_vbox

style prefex_label is pref_label
style prefex_label_text is pref_label_text
style prefex_button is gui_button
style prefex_button_text is gui_button_text
style prefex_vbox is pref_vbox

style slider_label is pref_label
style slider_label_text is pref_label_text
style slider_slider is gui_slider
style slider_button is gui_button
style slider_button_text is gui_button_text
style slider_pref_vbox is pref_vbox

style mute_all_button is check_button
style mute_all_button_text is check_button_text

style pref_label:
    top_margin 5
    bottom_margin 0
    right_margin 15
    xsize 240
style slider_label:
    right_margin 0
style pref_label_text:
    size 35
    xalign 1.0
    font "images/fonts/BravoSC.otf"
style slider_label_text:
    xalign 0.0
style radio_vbox:
    spacing gui.pref_button_spacing
style radio_button:
    yalign 0.5
    top_margin 5
    right_margin 25
    properties gui.button_properties("radio_button")
    xsize 240
    foreground "gui/button/radio_[prefix_]foreground.png"
style prefsmaller is radio_button:
    xsize 150
style radio_button_text:
    properties gui.button_text_properties("radio_button")
style prefsmaller_text is radio_button_text
style prefex_vbox:
    spacing gui.pref_button_spacing
style prefex_button:
    yalign 0.5
    top_margin 5
    right_margin 10
    left_margin 15
    padding (4,4,4,4)
    xsize 240
    hover_background "gui/button/prefex_hover_background.png"
style prefex_button_text:
    properties gui.button_text_properties("radio_button")
style check_vbox:
    spacing gui.pref_button_spacing
style check_button:
    properties gui.button_properties("check_button")
    foreground "gui/button/check_[prefix_]foreground.png"
style check_button_text:
    properties gui.button_text_properties("check_button")
style slider_slider:
    xsize 500
    ysize 35
    left_bar "gui/bar/left.png"
    right_bar "gui/bar/right.png"
    thumb "gui/bar/thumb.png"
    thumb_offset 11
    left_gutter 12
    right_gutter 12
style slider_button:
    properties gui.button_properties("slider_button")
    yalign 0.5
    left_margin 10
style slider_button_text:
    properties gui.button_text_properties("slider_button")
style slider_vbox:
    xsize 450
style prefbg is empty
style prefbg:
    background "images/UI/prefbg.png"
    left_padding 100
    ysize 50
    xsize 1100
style gamewipe_button:
    ysize 56
    xsize 275
    background "images/UI/wipe_button_idle.png"
    hover_background "images/UI/wipe_button_hover.png"
    top_padding 7
    left_padding 40
    xalign 0.5
style gamewipe_button_text:
    color "#ffffff"
    hover_color "#33cc00"
    size 30









screen history():
    tag menu



    predict False

    use game_menu(_("History"), scroll=("vpgrid" if gui.history_height else "viewport"), yinitial=1.0):

        style_prefix "history"
        if len(_history_list) == 250:
            window:
                xfill True
                ysize 120
                has hbox
                xalign 0.5
                xsize 1100
                ysize 120
                add "images/sprites/history_empty.png"
                window:
                    style "history_narrator"
                    text "[ SCRIPT is limited to 250 entries for performance ]":
                        substitute False
                        xalign 0.5
                        text_align 0.5
                        style "history_narrator_text"
                add "images/sprites/history_empty.png"
        for h in _history_list:
            if "{nw}" in h.what or h.what == " ":
                pass
            else:
                window:
                    xfill True
                    ysize 120
                    has hbox
                    xalign 0.5
                    xsize 1100
                    ysize 120
                    if h.who:
                        if h.who == player_name and h.image_tag != "ren" and h.image_tag != "strade":
                            window style "history_icon":
                                add "images/sprites/history_player.png"
                            window:
                                style "history_player"
                                has text h.what
                                substitute False
                                xalign 0.0
                                if len(h.what) >= 90:
                                    size 20
                                style "history_player_text"
                            add "images/sprites/history_empty.png"
                        elif h.who == "choice":
                            add "images/sprites/history_empty.png"
                            window:
                                style "history_choice"
                                has text h.what
                                substitute False
                                xalign 0.5
                                text_align 0.5
                                if len(h.what) >= 90:
                                    size 20
                                style "history_choice_text"
                            add "images/sprites/history_empty.png"
                        else:
                            add "images/sprites/history_empty.png"
                            window:
                                style "history_npc"
                                has text h.what
                                substitute False
                                xalign 1.0
                                if len(h.what) >= 90:
                                    size 20
                                style "history_npc_text"
                            window style "history_icon":
                                if h.who == "Strade" or h.who == "Stranger":
                                    add "images/sprites/history_strade.png"
                                else:
                                    add "images/sprites/history_ren.png"
                    else:
                        add "images/sprites/history_empty.png"
                        window:
                            style "history_narrator"
                            has text h.what
                            substitute False
                            xalign 0.5
                            text_align 0.5
                            if len(h.what) >= 90:
                                size 20
                            style "history_narrator_text"
                        add "images/sprites/history_empty.png"

        if not _history_list:
            label _("The dialogue history is empty.")




define gui.history_allow_tags = { "alt", "noalt", "rt", "rb", "art" }
style history_window is empty

style historytextholder:
    xsize gui.history_text_width
    min_width gui.history_text_width
    ysize 120
style history_text:
    yalign 0.5
style history_player is historytextholder:
    text_align 0.0
    background "images/UI/history_bg_player.png"
    padding (75,25,30,25)
style history_npc is historytextholder:
    text_align 1.0
    background "images/UI/history_bg_npc.png"
    padding (30,25,75,25)
style history_narrator is historytextholder:
    text_align 0.5
style history_choice is historytextholder:
    background "images/UI/history_bg_choice.png"
    padding (75,25,75,25)
    text_align 0.5
style history_player_text is history_text:
    xalign 0.0
style history_npc_text is history_text:
    xalign 1.0
style history_narrator_text is history_text:
    xalign 0.5
style history_choice_text is history_text:
    xalign 0.5
    color "#33cc00"
style history_icon:
    top_padding 10







screen help():
    tag menu


    default device = "keyboard"

    use game_menu(_("Help"), scroll="vpgrid"):

        style_prefix "help"

        vbox:
            spacing 15

            hbox:

                textbutton _("Keyboard") action SetScreenVariable("device", "keyboard")
                textbutton _("Mouse") action SetScreenVariable("device", "mouse")

                if GamepadExists():
                    textbutton _("Gamepad") action SetScreenVariable("device", "gamepad")

            if device == "keyboard":
                use keyboard_help
            elif device == "mouse":
                use mouse_help
            elif device == "gamepad":
                use gamepad_help

            null height 30

screen keyboard_help():

    hbox:
        label _("Enter")
        text _("Advances dialogue and activates the interface.")

    hbox:
        label _("Space")
        text _("Advances dialogue without selecting choices.")

    hbox:
        label _("Arrow Keys")
        text _("Navigate the interface.")

    hbox:
        label _("Escape")
        text _("Accesses the game menu.")

    hbox:
        label _("Ctrl")
        text _("Skips dialogue while held down.")

    hbox:
        label _("Tab")
        text _("Toggles dialogue skipping.")

    hbox:
        label ""
        text _("Skipping behaviour can be customized in Preferences.") style "help_explain"

    hbox:
        label _("Page Up")
        text _("Rolls back to earlier dialogue.")

    hbox:
        label _("Page Down")
        text _("Rolls forward to later dialogue.")

    hbox:
        label "H"
        text _("Hides the user interface.")

    hbox:
        label ""
        text _("The user interface will be brought back by clicking anywhere or hitting any key.") style "help_explain"

    hbox:
        label "S"
        text _("Takes a screenshot.")

    hbox:
        label ""
        text _("Screenshots will appear in your Photo Gallery under Unlockables. You can have up to 60 screenshots in your Gallery, and you can delete ones you don't want with the 'x' button on the upper right hand corner of each screenshot.") style "help_explain"

    hbox:
        label "V"
        text _("Toggles assistive self-voicing.")

    hbox:
        label ""
        text _("Ren'Py supports a self-voicing mode in which a speech synthesizer is used to read out text and other interface elements. This is intended to make Ren'Py games accessible to the vision impaired.") style "help_explain"

    hbox:
        label "Shift+A"
        text _("Opens the accessibility menu.")


screen mouse_help():

    hbox:
        label _("Left Click")
        text _("Advances dialogue and activates the interface.")

    hbox:
        label _("Middle Click")
        text _("Hides the user interface.")

    hbox:
        label _("Right Click")
        text _("Accesses the game menu.")

    hbox:
        label _("Mouse Wheel Up\nClick Rollback Side")
        text _("Rolls back to earlier dialogue.")

    hbox:
        label _("Mouse Wheel Down")
        text _("Rolls forward to later dialogue.")


screen gamepad_help():

    hbox:
        label _("Right Trigger\nA/Bottom Button")
        text _("Advances dialogue and activates the interface.")

    hbox:
        label _("Left Trigger\nLeft Shoulder")
        text _("Rolls back to earlier dialogue.")

    hbox:
        label _("Right Shoulder")
        text _("Rolls forward to later dialogue.")


    hbox:
        label _("D-Pad, Sticks")
        text _("Navigate the interface.")

    hbox:
        label _("Start, Guide")
        text _("Accesses the game menu.")

    hbox:
        label _("Y/Top Button")
        text _("Hides the user interface.")

    textbutton _("Calibrate") action GamepadCalibrate()


style help_button is gui_button
style help_button_text is gui_button_text
style help_label is gui_label
style help_label_text is gui_label_text
style help_text is gui_text

style help_explain is help_text:
    color "#aaa"
    size 25

style help_button:
    properties gui.button_properties("help_button")
    xmargin 8
    ymargin 20

style help_button_text:
    properties gui.button_text_properties("help_button")

style help_label:
    xsize 300
    right_padding 20

style help_label_text:
    size 30
    xalign 1.0
    text_align 1.0
    font "images/fonts/BravoSC.otf"














screen confirm(message, yes_action, no_action):


    modal True

    zorder 20000

    style_prefix "confirm"

    add "darken"

    frame at confirmtilter:

        has vbox
        xalign .5
        yalign .5
        spacing 30

        label _(message):
            style "confirm_prompt"
            xalign 0.5

        hbox:
            xalign 0.5
            spacing 100

            textbutton _("Yes") action yes_action
            textbutton _("No") action no_action


    key "game_menu" action no_action


style confirm_frame is gui_frame
style confirm_prompt is gui_prompt
style confirm_prompt_text is gui_prompt_text
style confirm_button is gui_medium_button
style confirm_button_text is gui_medium_button_text

style confirm_frame:
    background Frame("images/UI/confirm_bg.png",20,20)
    padding (50,50)
    xalign .5
    yalign .5

style confirm_prompt_text:
    text_align 0.5
    layout "subtitle"

style confirm_button:
    properties gui.button_properties("confirm_button")

style confirm_button_text:
    properties gui.button_text_properties("confirm_button")

screen okmessage(message):


    modal True

    zorder 200

    style_prefix "confirm"

    add "darken"

    frame at confirmtilter:

        has vbox
        xalign .5
        yalign .5
        spacing 30

        label _(message):
            style "confirm_prompt"
            xalign 0.5

        hbox:
            xalign 0.5
            spacing 100

            textbutton _("OK") action Hide()


    key "game_menu" action Hide()









screen skip_indicator():

    zorder 100
    style_prefix "skip"

    frame:

        has hbox
        spacing 6

        text _("Skipping")

        text "▸" at delayed_blink(0.0, 1.0) style "skip_triangle"
        text "▸" at delayed_blink(0.2, 1.0) style "skip_triangle"
        text "▸" at delayed_blink(0.4, 1.0) style "skip_triangle"



transform delayed_blink(delay, cycle):
    alpha .5

    pause delay

    block:
        linear .2 alpha 1.0
        pause .2
        linear .2 alpha 0.5
        pause (cycle - .4)
        repeat


style skip_frame is empty
style skip_text is gui_text
style skip_triangle is skip_text

style skip_frame:
    ypos gui.skip_ypos
    ysize 67
    background Frame("images/UI/notify.png", gui.notify_frame_borders, tile=gui.frame_tile)
    padding (20,18,90,0)

style skip_text:
    size gui.notify_text_size

style skip_triangle:


    font "DejaVuSans.ttf"









screen notify(message):

    zorder 1000
    style_prefix "notify"

    frame at notify_appear:
        text message

    timer 3.25 action Hide('notify')


transform notify_appear:
    on show:
        alpha 0
        xoffset -250
        easein .25 alpha 1.0 xoffset 0
        easein .05 xoffset -5
    on hide:
        easein .05 xoffset 0
        easeout .25 xoffset -1280


style notify_frame is empty
style notify_text is gui_text

style notify_frame:
    ypos gui.notify_ypos
    ysize 67
    background Frame("images/UI/notify.png", gui.notify_frame_borders, tile=gui.frame_tile)
    padding (20,18,90,0)

style notify_text:
    properties gui.text_properties("notify")









screen nvl(dialogue, items=None):

    window:
        style "nvl_window"

        has vbox
        spacing gui.nvl_spacing


        if gui.nvl_height:

            vpgrid:
                cols 1
                yinitial 1.0

                use nvl_dialogue(dialogue)

        else:

            use nvl_dialogue(dialogue)



        for i in items:

            textbutton i.caption:
                action i.action
                style "nvl_button"

    add SideImage() xalign 0.0 yalign 1.0


screen nvl_dialogue(dialogue):

    for d in dialogue:

        window:
            id d.window_id

            has fixed
            yfit gui.nvl_height is None

            if d.who is not None:

                text d.who:
                    id d.who_id

            text d.what:
                id d.what_id




define config.nvl_list_length = gui.nvl_list_length

style nvl_window is default
style nvl_entry is default

style nvl_label is say_label
style nvl_dialogue is say_dialogue

style nvl_button is button
style nvl_button_text is button_text

style nvl_window:
    xfill True
    yfill True

    background "gui/nvl.png"
    padding gui.nvl_borders.padding

style nvl_entry:
    xfill True
    ysize gui.nvl_height

style nvl_label:
    xpos gui.nvl_name_xpos
    xanchor gui.nvl_name_xalign
    ypos gui.nvl_name_ypos
    yanchor 0.0
    xsize gui.nvl_name_width
    min_width gui.nvl_name_width
    text_align gui.nvl_name_xalign

style nvl_dialogue:
    xpos gui.nvl_text_xpos
    xanchor gui.nvl_text_xalign
    ypos gui.nvl_text_ypos
    xsize gui.nvl_text_width
    min_width gui.nvl_text_width
    text_align gui.nvl_text_xalign
    layout ("subtitle" if gui.nvl_text_xalign else "tex")

style nvl_thought:
    xpos gui.nvl_thought_xpos
    xanchor gui.nvl_thought_xalign
    ypos gui.nvl_thought_ypos
    xsize gui.nvl_thought_width
    min_width gui.nvl_thought_width
    text_align gui.nvl_thought_xalign
    layout ("subtitle" if gui.nvl_text_xalign else "tex")

style nvl_button:
    properties gui.button_properties("nvl_button")
    xpos gui.nvl_button_xpos
    xanchor gui.nvl_button_xalign

style nvl_button_text:
    properties gui.button_text_properties("nvl_button")




screen splash_warnings():
    text "{size=120}{font=images/fonts/spectrashell.otf}{color=#33cc00}THIS GAME IS HORRORPORN{/color}{/font}{/size}" at sw_title
    text "{size=20}This game includes dark themes like murder, gore, suicide, and sexual assault.\nIt is not a dating game, it is not a parable, and it is not an example of BDSM or any healthy form of relationship.\nIt's just a freaky story where bad things happen ;){vspace=20}{size=30}This game is 18+!!!{/size}{vspace=20}If you are under 18 and an adult is trying to show you this game, they're a loser and a creep. Get rid of them.\nCheck out the warnings page if you want to see specific warnings.{/size}" style "sw_warning_text" at sw_text
    textbutton "OK" action Jump("keepgoing") style "warningbutton" at sw_button1
    textbutton "Warnings" action ShowMenu("warnings") style "warningbutton" at sw_button2
    add "splash_AI"
    on "hide" action With(Dissolve(0.25))
    on "show" action With(Dissolve(0.25))
style sw_warning_text:
    text_align 0.5
style warningbutton is button:
    xsize 200
    background Frame("images/UI/button_bg.png",1,1)
    hover_background Frame("images/UI/button_bg_hover.png",1,1)
    text_align 0.5
    xalign 0.5
style warningbutton_text is button_text:
    size 50
    color "#FFFFFF"
    hover_color "#33cc00"
    text_align 0.5
    xalign 0.5
screen credits():
    predict False tag menu

    $ supporters = [("A S", 23),("Adam + Pj", 23),("Adriana (Ren) K", 3),("AesopBeanie", 2),("Agent", 7),("Agnes G", 1),("Akiokid", 12),("Akira", 3),("AL3X", 15),("Alexa", 2),("Alice", 18),("Alper", 1),("alyxtried", 17),("amalthea", 23),("amandnya", 17),("Amb3r", 2),("⋆.˚ ★— Amy", 2),("Ana TryHard", 15),("anal", 1),("Andy Demchuk", 1),("angie", 7),("Animeshen", 2),("AntoVyne", 11),("ash cooke", 2),("Ashely Reel", 3),("AshJson", 1),("Ashterial", 1),("Asi Sansell & Moonlit Spires", 1),("Astrafluff", 1),("Aswhy", 23),("AubeStars", 1),("Aufhocker", 15),("Avery McKenzie", 1),("Avi_the_sunshine", 1),("AzzyDoesntExist", 23),("Bambi & Remi", 9),("Batowa", 14),("BaubleGum", 5),("Baxterbaxter", 1),("Be-gay-do-crimes", 11),("beanie", 10),("Beav", 5),("BebbyB00", 12),("BEHEMOTH", 3),("Belzie", 3),("Beth Riggin", 11),("Bibi", 2),("Bird", 2),("bitter", 17),("Bláck", 1),("Blair o_o", 3),("BlanketTyrant", 5),("BloodstainsandHeartache", 23),("blueboibitch", 7),("BlueChainFoxx", 4),("Богдан Тян", 3),("Boneberry", 1),("Bonsai Dryad", 18),("BROODSKY", 1),("bubicupcake", 1),("Bunky", 21),("Bunnie", 7),("BuriedInTheForest", 1),("buttercup", 1),("Camille", 1),("candycannibal", 23),("Carly moody", 7),("Carnivore", 1),("Carolynn", 8),("C4s3y_crypt1d", 2),("CatzKillingz", 1),("Celty", 8),("censoredmuse", 23),("Chad", 5),("Cherriow", 8),("CheshyreKattze", 12),("Churropi", 8),("ClockworkBliss", 5),("Clownthulhu", 4),("Cole Morgan", 2),("Corpseshack!", 5),("Cosmic Kuya", 7),("CrapKenny", 1),("Crow", 9),("Cry", 1),("Cryptic Rainbows", 17),("CurbstompCutie", 2),("Curly", 14),("cythera", 17),("David Hitt", 14),("DeathsAnubis", 7),("deerSkullz", 23),("Delores Lena", 1),("Demon Mage", 1),("deputiized", 6),("Device Devil", 15),("Doll", 4),("DragonOpossum", 11),("Dream Wolf", 6),("DreamingAna", 6),("Dredd", 11),("druppy", 2),("ebear", 1),("Echooo", 18),("Egokinn", 2),("EldritchNPJ", 4),("ELK", 5),("Ellesent", 8),("Elliot Valentine", 23),("Emi", 9),("entsutcliff", 23),("EpikkRen", 2),("ErraticSerpent", 2),("every1ne", 1),("EVIL AND FIZZY", 2),("Fainted flesh", 1),("FAIRYYRING", 1),("Farina Aaria", 9),("FarShootingStar", 18),("Farz Murphy", 6),("Ferris", 5),("Filthyyfox", 4),("FireballUwu", 6),("Fizzy", 5),("FlorecitaPicante", 1),("FluffyTail", 23),("FonderUnicorn70", 19),("FormaldeHound", 1),("Found_Footage", 3),("G.C.Any", 1),(". ݁₊ ⊹gavin⊹₊ ݁.", 4),("ghostliejaz", 5),("ghoulishUmbra", 9),("ghoulfr13nd", 1),("gifted burnout", 1),("Gills", 14),("Gills", 7),("Gorebucket", 18),("Gorewhores", 1),("Gory.goodboy", 11),("?Goth Moth God?", 5),("grün-persephone", 4),("_grrachi", 1),("Haley Stillman", 1),("HAMUL", 1),("Hannah", 4),("happy cow", 6),("haroo", 1),("HaruhiHeart", 5),("Hatori", 6),("heartsgorexxx", 1),("Hellebore", 7),("Helpfulfoxsenko", 23),("hitomi kaito", 2),("hogstahp", 3),("Hollow Monarch", 1),("horsebeater", 2),("Ibumale", 1),("IndigoMoth", 1),("iridian ♥", 18),("Iris M.", 4),("isabellesbias", 1),("Isy_renhanalover", 1),("jackknifeJaws", 4),("JasperDap", 22),("Jean_Is_Not_Cool", 1),("Jeremy Fitzgerald", 4),("JIM - PhoenixLearner", 1),("Jordyn", 19),("Kareem Adam", 1),("Katelynn (HimbeereRose)", 23),("Kaylin AND Jordan", 2),("KEFY", 2),("keikei", 2),("Keito Bun", 1),("kennie", 21),("kikibadger", 15),("Kimi-Chi", 4),("K1SMET115", 3),("Kitana Hendrix", 16),("Kitt", 22),("KK", 7),("Kludd", 1),("Kn4ng_k0ng", 1),("Knifecoin_Life", 4),("Koda", 1),("Koko", 1),("Kontrabanned", 20),("Kota", 6),("Kristina Mothy", 16),("Krystalwithakay", 7),("Kvet", 21),("Lacrimothsa", 12),("Lastelle", 2),("Legs", 7),("Leotes", 3),("Less Life", 6),("LewdNeko", 3),("Libby Macdonald", 1),("Lilkrissmuffet", 11),("LilMansDetritus", 23),("♥ Lily & Miu", 2),("Lily the Instabile", 3),("Linor", 4),("Livid.Livi", 6),("LocalGoblins", 2),("Lord_Of_The_Harvest", 1),("Loretti", 23),("lotion_in_basket", 8),("LuziChan", 5),("Lylac Tipo", 3),("Lypa", 23),("Macaroni Flute", 1),("MaidenRage", 3),("Mallyn", 3),("Malpertuis", 23),("Manda", 16),("ManEatingPoptart", 9),("Mape", 1),("Marblue", 18),("Mashyro", 1),("massacre.girl", 7),("Max", 1),("MaydayGirlboss", 2),("Meatloaf", 1),("Mellten", 3),("MelonBa11s", 12),("Mesothelioma", 5),("michaela", 3),("Michaela666", 6),("Milk Tea Spring", 14),("Milk Toast", 17),("milkbun", 14),("♥ Milo + Hazel ♥", 1),("Minabena", 2),("Minime", 13),("mino", 3),("Minsky Haza", 1),("Misha", 2),("Moonchild", 5),("Moonkehy", 9),("MorbidMenagerie", 23),("Mori", 23),("M07H_M4N", 11),("mpkpc", 1),("MrFishess", 23),("MynthOO", 16),("mysticMeatstick", 6),("nagi_nats", 6),("nanecchi", 16),("Nanyaneko", 2),("NewWoldPhoenix", 23),("9091.89", 18),("Niriel Dream", 2),("NMRspindoc", 7),("Noi", 8),("noxphoria", 4),("Observer-Enzo", 6),("Orcinius", 2),("Oscar + Gabe", 4),("Otaku Vs. Weeb", 13),("Owenwilsonkisser (hedwig)", 1),("Pandora", 11),("PanicDracoFelidae", 13),("Pantatoz", 7),("paracostic", 7),("parrskerr", 2),("Pawberries", 8),("PAX", 23),("PennyFaust", 17),("Pfincess", 21),("pikameru", 3),("Pinionbrightleaf", 2),("pk", 6),("plapx3", 1),("pleatedfocus", 10),("Polythix", 4),("Pomaranckka", 5),("ponjara", 2),("Possad", 10),("Protonenergy12", 17),("Pudding Bear", 15),("Pup", 11),("Pup Kody", 6),("Purple Fluff", 3),("PsychoKatth", 4),("R4d1c4l_L3nny", 6),("radiojamming", 6),("Ransom E.W.", 7),("Rare Wind", 23),("rav", 1),("Rayne", 20),("RaynieYogurt", 3),("Rebeccah", 11),("Rebekah Barts (eckkeh)", 1),("Reine Ken Vandyke", 1),("Rel", 4),("Remy", 10),("Ren_LeijonX3", 4),("Rene Rae", 20),("Ren's Waifu - lovemedead", 1),("Richie", 8),("Ricochet Kreibich", 1),("rikony", 1),("Roewood", 3),("Rotten God", 7),("roro", 1),("Rowan dog", 5),("Ruby Hamilton", 7),("saedperix", 5),("Sage !?", 2),("sakipo !", 2),("Samantha Landeros", 18),("Sarah", 16),("S4T4N1CBASTARD", 6),("schizobrony2012", 14),("Seb", 1),("SeikoRose", 1),("Sero Baloney Phony", 1),("Setra", 6),("Seven", 7),("72Ried", 1),("ShadowyOne", 19),("Shark Bait", 7),("shiftedvoid", 1),("Shugarube", 3),("Shuozhi(Perce555)", 2),("Shyniece Betts", 2),("sich_rich", 18),("SillyBoy", 1),("SILVSOMNIA", 1),("SirCaptainRainbow", 1),("Siroplasm", 15),("sixthseason", 1),("Siyenna", 2),("skuppenish", 1),("Sleepy Tea", 3),("Sly", 17),("Smilingfemsweden", 17),("Smokey The Cat", 15),("Snowyowl74", 3),("Some Joker", 17),("Sonja Archaman", 9),("Soriku", 9),("SPINAL", 1),("spongeunction", 9),("SpookieSoftie", 9),("Spookycereals", 1),("SproutMole", 11),("Stawrlite", 3),("STECHOW", 14),("Stossgebet", 2),("Strade All Up In My Business", 1),("strade's hausfrau", 7),("strawberry squid", 15),("Sugar Tears", 1),("Sumi", 22),("Summer Rose", 12),("Sumper", 11),("Sunny", 7),("Sunny!! :)", 2),("Super Cumshot cotleta999", 2),("svshi", 2),("Swaggeroonie", 5),("sweet peaches", 3),("Sylphite", 4),("Sylveonet", 1),("Tabby", 3),("TAIFU_AT", 13),("TaiTai", 23),("Taylor Kaine", 23),("Teddy Bailey", 8),("The Fox Conglomerate", 1),("Thelastohioan", 4),("ThreeYrsLost (Adrian)", 5),("TickledTrickster", 1),("tiff gaming", 2),("Trash Doll", 14),("Trollfolk", 3),("TudAy", 15),("Tully", 23),("Unifuckincorn", 12),("Valentine and Ayden", 2),("Veren", 1),("vilefates", 5),("Villain_Simp", 1),("v1oletqu4rtz", 22),("Vin Céleste", 4),("void.ex", 1),("Voidopod", 2),("Voids Voids Voids", 15),("V0w0ga", 5),("vvampirevomitt_", 1),("wackadoodle", 1),("Willow Kaiser", 1),("wirg", 1),("WitchyMelon", 1),("wOe_C_D", 7),("wo1fu", 1),("worphlus", 16),("worrmgutssss", 19),("Wren Clayton", 5),("xCreampufff", 11),("xendeoide", 13),("Xetozok", 2),("Yami", 3),("yaness", 2),("Yenkia", 1),("Yemu", 2),("Yoogeurt", 3),("Yuanzi Mariko", 1),("Yuki Flausch", 22),("Yumo WoWo", 2),("Zero", 1),("Zima", 14),("ZonTheRabbit", 1),("Z0ney_K", 1)]



    use game_menu(_("Credits"), scroll="vpgrid"):

        style_prefix "credits"

        vbox:
            xfill True
            null height 20
            label "[config.name!t] - Version [config.version!t]"
            text _("Made with Ren'Py [renpy.version_only]")
            null height 20

            label "Script, Art, Coding, and Music"
            text _("Gatobob")
            null height 20

            label "Alpha Testers"
            text _("Alice, Amalthea, Echooo, FluffyTail, LilMansDetritus, SpookyPuptarts, TweakerWolf, Zerotozero")
            text _("The Alpha Testers not only helped find early bugs, spelling mistakes, and continuity errors,\n but gave a lot of crucial advice and critique, shaping the game into something much\nbetter than I could have made myself.") style "creditsnote"
            null height 20

            label "Financial Supporters"
            text _("These people put food on my table and clothes on my back. If it weren't for them, this game wouldn't exist.") style "creditsnote"
            text _("____")
            null height 20
            vpgrid:
                cols 3
                xspacing 10
                yspacing 10
                allow_underfull True
                transclude

                for x in supporters:
                    $ supporter_name = x[0]
                    $ supporter_months = x[1]
                    $ supporter_symbol = "•"
                    $ supporter_symbols = supporter_symbol * supporter_months
                    $ supporter_flair_left = "images/UI/credits_splatter_left.png"
                    $ supporter_flair_right = "images/UI/credits_splatter_right.png"
                    $ flair_cover_size = 123-(int(round(5.347826*supporter_months)))
                    if supporter_months == 1:
                        $ monthmultiple = ""
                    else:
                        $ monthmultiple = "s"
                    vbox style "creditholder":
                        text _("[supporter_name]") style "supporter_name"
                        hbox style "monthholder":
                            window style "flair_left":
                                window style "flair_left_cover":
                                    xsize flair_cover_size
                            text _("  [supporter_months] Month[monthmultiple] ") style "supporter_time"
                            window style "flair_right":
                                window style "flair_right_cover":
                                    xsize flair_cover_size

            label "Fonts"
            text _("{font=images/fonts/BravoSC.otf}Bravo{/font}/{font=images/fonts/BravoSCT.otf}Bravo{/font} by Michael Chereda\n{font=images/fonts/OpenDyslexic-Regular.otf}Open Dyslexic{/font} by Bitstream\n{font=images/fonts/spectrashell.otf}Spectrashell{/font} by Typodermic Fonts\n{font=images/fonts/SpringPeace.ttf}Spring Peace{/font} by Seemly Fonts")
            null height 20

            label "Last But Definitely Not Least"
            text _("I want to thank everyone who stood by me through a difficult time. Thank you for believing in me and supporting me.")
            null height 20
    on "replace" action Play("music", "audio/music_credits.ogg", selected=True)
    on "replaced" action Stop("music", fadeout=0.5)
style flair_left:
    background "images/UI/credits_splatter_left.png"
    xsize 123
    ysize 9
    xfill True
    yoffset 5
style flair_left_cover:
    background Frame("images/UI/credits_splatter_cover_left.png",0,0)
    ysize 9
    xfill False
style flair_right:
    background "images/UI/credits_splatter_right.png"
    xsize 123
    ysize 9
    xfill True
    yoffset 5
style flair_right_cover:
    background Frame("images/UI/credits_splatter_cover_right.png",0,0)
    ysize 9
    xfill False
    xalign 1.0
style credits_label is gui_label:
    text_align 0.5
    xalign 0.5
style credits_label_text is gui_label_text:
    size gui.label_text_size
    font "images/fonts/BravoSC.otf"
    text_align 0.5
    xalign 0.5
style credits_text is gui_text:
    text_align 0.5
    xalign 0.5
    font "images/fonts/BravoRG.otf"
style creditsnote is credits_text:
    color "#aaa"
    size 20
style creditholder:
    xysize (400,100)
    text_align 0.5
style monthholder:
    yoffset -15
    xalign 0.5
style supporter_name:
    xalign 0.5
    font "images/fonts/BravoRG.otf"
    size 40
style supporter_time:
    xalign 0.5
    font "images/fonts/BravoRG.otf"
    size 20
    color "#33cc00"

screen unlockables():
    tag menu
    default unlockable_page = "endings"


    modal True

    use game_menu(_("Unlockables")):
        style_prefix "unlockables"
        hbox:
            frame:
                left_padding 20
                top_padding 50
                background "images/UI/unlockables_nav_bg.png"
                xsize 200
                has vbox
                if persistent.deathtokens < 1000:
                    text _("{size=30}{image=images/UI/deathtoken_small.png} [persistent.deathtokens]{/size}")
                else:
                    text _("{size=30}{image=images/UI/deathtoken_small.png} Damn{/size}")
                textbutton "Endings Collection" action SetScreenVariable("unlockable_page", "endings")
                textbutton "Achievements" action SetScreenVariable("unlockable_page", "achievements")
                textbutton "Photo Gallery" action SetScreenVariable("unlockable_page", "photos")
                textbutton "Concept Art" action SetScreenVariable("unlockable_page", "conceptart")
                if unlockable_page == "stradebio" or unlockable_page == "renbio":
                    textbutton "Character Bios" action SetScreenVariable("unlockable_page", "characters") style "fakeselected"
                else:
                    textbutton "Character Bios" action SetScreenVariable("unlockable_page", "characters")
                textbutton "Music Gallery" action [SetScreenVariable("unlockable_page", "music"),Stop("music"),Stop("ambient")]
                textbutton "Memelord Mode" action SetScreenVariable("unlockable_page", "meme")
                textbutton "Author's note" action SetScreenVariable("unlockable_page", "authornote")
            frame:
                xfill True
                left_padding 20
                background None
                if unlockable_page == "endings":
                    use endings
                elif unlockable_page == "photos":
                    use photos
                elif unlockable_page == "conceptart":
                    use conceptart
                elif unlockable_page == "achievements":
                    use achievements
                elif unlockable_page == "characters":
                    use characters
                elif unlockable_page == "renbio":
                    use renbio
                elif unlockable_page == "stradebio":
                    use stradebio
                elif unlockable_page == "music":
                    use musicgallery
                elif unlockable_page == "meme":
                    use memelordmode
                elif unlockable_page == "authornote":
                    use authornote

style fakeselected is navigation_button:
    ysize 43
style fakeselected_text is navigation_button_text:
    color "#ffffff"
    size 30
style unlockables_label is gui_label:
    text_align 0.5
    xalign 0.5
style unlockables_label_text is gui_label_text:
    size gui.label_text_size
    font "images/fonts/BravoSC.otf"
    text_align 0.5
    xalign 0.5
style unlockables_text is gui_text:
    text_align 0.5
    xalign 0.5
    font "images/fonts/BravoRG.otf"

screen endings():
    $ lenendings = len(persistent.endings)
    $ allendings = [("You killed his party", 0),("You were stabbed in the back", 0),("Your plan went to your head", 0),("An eye for an eye", 0),("You bit off more than you could chew", 0),("You got the axe", 0),("You led him to bloody freedom", 0),("You got a splitting headache", 0),("He left you breathless", 0),("You were torn to shreds", 0),("You struck first but not last", 0),("He gave you a new hole", 0),("He lit you up", 0),("Your life bled out", 0),("You lost your mind", 0),("You refused to entertain him", 0),("He loved you too much", 0),("You loved him too much", 0),("And your hands are bloody", 1),("And your hands are clean", 1),("You belong to him now", 1)]
    $ endingid = 0
    $ allhints = [("Turn a loaned knife on yourself."),("Try to use the knife as soon as you find it."),("Try to attack Strade with the knife."),("Try to attack Strade when he's very close."),("Pick a fight with Ren and give up."),("Fight Ren to the Death."),("Attack Strade while Ren is watching."),("Stop fighting the saw."),("Lose your knife and lose Strade's love."),("Treat Ren well but not too well, and leave a door unlocked."),("Stab a sleeping man."),("Make it to Day 4 with no surprises."),("Make a mistake on Night 3"),("Run out of blood."),("Run out of sanity."),("React to Strade as little as possible."),("Fill Strade's affection meter."),("Fill Strade's affection meter while adoring him."),("Successfully murder Strade."),("Restrain Strade and escape."),("Make it to Day 4 after surprising and entertaining Strade."),]
    $ allwalkthroughs = [("Intro: Any Choices Work\nNight Zero: Any Choices Work\nDay 1: (Cry) (Stay Still) ({color=#33cc00}'I'll do anything you want!'{/color}) ({color=#33cc00}'Okay. I'll do it.'{/color}) ({color=#33cc00}Obey Him{/color}) ({color=#33cc00}Stab Yourself{/color}) ({color=#33cc00}Struggle Event: Succeed{/color})"),("Intro: Any Choices Work\nNight Zero: Any Choices Work\nDay 1: Any Choices To Remain Alive\nNight 1: ({color=#33cc00}Use the hands button repeatedly until you get free{/color}) ({color=#33cc00}Search the drawer on the right to get the knife{/color}) ({color=#33cc00}Use the knife button{/color})"),("Intro: Any Choices Work\nNight Zero: Any Choices Work\nDay 1: Any Choices To Remain Alive\nNight 1: ({color=#33cc00}Use the hands button repeatedly until you get free{/color}) ({color=#33cc00}Search the drawer on the right to get the knife{/color}) ({color=#33cc00}Use Rest button{/color})\nDay 2: ('Uh... Sure...') ({color=#33cc00}Use the knife button as soon as it appears{/color})"),("Intro: ({color=#33cc00}(Flirt) 'Yeah, I think I was waiting for you!'{/color}) ({color=#33cc00}'I'm ___ It's nice to meet you!'{/color}) ('No Thanks.') ('Yeah.') ('No thanks, I'm good.') ('Really? That's interesting!') ({color=#33cc00}Lean into him{/color}) (Cry) (Bite his hand) (Let him do it) (Sit down on the floor)\nNight Zero: Any Choices Work\nDay 1: (Cry) (Stay still) (Prepare yourself) ({color=#33cc00}'Yes.'{/color}) ({color=#33cc00}'They're perfect...'{/color}) ({color=#33cc00}Lean into it{/color}) ('Don't leave me!')\nNight 1: ({color=#33cc00}Use the hands button repeatedly until you get free{/color}) ({color=#33cc00}Search the drawer on the right to get the knife{/color}) ({color=#33cc00}Use Rest button{/color})\nDay 2: ('Uh... Sure...') (Eat the bar quickly) ('... Thanks.') (Wait quietly) ({color=#33cc00}Choose the Drill{/color}) ('I don't know!') (Relax) (Groan in pain) ({color=#33cc00}Moan softly{/color}) ({color=#33cc00}Use the knife button- but only after Strade gets very close{/color})"),("Intro: Any Choices Work\nNight Zero: Any Choices Work\nDay 1: Any Choices To Remain Alive\nNight 1: ({color=#33cc00}Look in the top left corner of the screen{/color}) ({color=#33cc00}Stay quiet{/color}) ({color=#33cc00}Use the hands button repeatedly until you get free{/color}) ({color=#33cc00}Search the drawer on the right to get the knife{/color}) ({color=#33cc00}Use Rest button{/color})\nDay 2: Any Choices To Remain Alive\nNight 2: ({color=#33cc00}'Who are you?'{/color}) ({color=#33cc00}'Are you... like me, then?'{/color}) ({color=#33cc00}'How did you end up like this?'{/color}) ({color=#33cc00}When Ren offers the pill, use the knife button{/color}) ({color=#33cc00}Beg him to stop{/color}) (Any choice)"),("Intro: Any Choices Work\nNight Zero: Any Choices Work\nDay 1: Any Choices To Remain Alive\nNight 1: ({color=#33cc00}Look in the top left corner of the screen{/color}) ({color=#33cc00}Stay quiet{/color}) ({color=#33cc00}Use the hands button repeatedly until you get free{/color}) ({color=#33cc00}Search the drawer on the right to get the knife{/color}) ({color=#33cc00}Use Rest button{/color})\nDay 2: Any Choices To Remain Alive\nNight 2: ({color=#33cc00}'Who are you?'{/color}) ({color=#33cc00}'Are you... like me, then?'{/color}) ({color=#33cc00}'How did you end up like this?'{/color}) ({color=#33cc00}When Ren offers the pill, use the knife button{/color}) ({color=#33cc00}Keep fighting{/color}) ({color=#33cc00}Struggle Event: Succeed{/color})"),("Intro: Any Choices Work\nNight Zero: Any Choices Work\nDay 1: Any Choices To Remain Alive\nNight 1: ({color=#33cc00}Look in the top left corner of the screen{/color}) ({color=#33cc00}'Hey!'{/color}) ({color=#33cc00}Tell the truth{/color}) ({color=#33cc00}Stay Awake{/color}) ({color=#33cc00}Use the hands button repeatedly until you get free{/color}) ({color=#33cc00}Search the drawer on the right to get the knife{/color}) ({color=#33cc00}Use Rest button{/color})\nDay 2: Any Choices To Remain Alive\nNight 2: (Any choices until Strade arrives) (Stay out of it) ({color=#33cc00}Use the knife button when it appears{/color})"),("Intro: Any Choices Work\nNight Zero: Any Choices Work\nDay 1: Any Choices To Remain Alive\nNight 1: (Use The Rest Button)\nDay 2: Any Choices To Remain Alive\nNight 2: (Use The Rest Button)\nDay 3: ('It really hurts...') ({color=#33cc00}Stay still{/color}) ('Scared!') ({color=#33cc00}Struggle Event: Fail{/color})"),("Intro: Any Choices Work\nNight Zero: Any Choices Work\nDay 1: Any Choices To Remain Alive\nNight 1: ({color=#33cc00}Use the hands button repeatedly until you get free{/color}) ({color=#33cc00}Search the drawer on the right to get the knife{/color}) ({color=#33cc00}Use Rest button{/color})\nDay 2: Any Choices To Remain Alive\nNight 2: (Use The Rest Button)\nDay 3: ('It really hurts...') ({color=#33cc00}Attack him{/color})\nExtra Note: You must keep Strade's Heart Meter below Full-Orange"),("Intro: ('Um, do I know you?') ('... ___.') ('No thanks.') ('Yeah.') ('I said I don't want one.') ('Engineering?') ({color=#33cc00}Push his arm away{/color}) ({color=#33cc00}Scream{/color}) ({color=#33cc00}Attack him{/color}) ({color=#33cc00}Get away from him{/color}) ({color=#33cc00}Resist him{/color})\nNight Zero: ({color=#33cc00}Scream for help{/color}) ('...') (Let him go) ({color=#33cc00}Scream at the other voice for help{/color})\nDay 1: Any Choices to Remain Alive and Be Resistant\nNight 1: ({color=#33cc00}Look in the top left corner of the screen{/color}) ({color=#33cc00}Stay quiet{/color}) ({color=#33cc00}Use the hands button repeatedly until you get free{/color}) ({color=#33cc00}Search the drawer on the right to get the knife{/color}) ({color=#33cc00}Use Rest button{/color})\nDay 2: Any Choices to Remain Alive and Be Resistant\nNight 2:  ({color=#33cc00}'Who are you?'{/color}) ({color=#33cc00}'Are you... like me, then?'{/color}) ({color=#33cc00}'But then... Why? Why even come down here?'{/color}) ({color=#33cc00}Nod at him{/color}) ({color=#33cc00}Search the left hand drawer in the basement and take the ties{/color}) ({color=#33cc00}Look down and open the drain on the floor{/color}) ({color=#33cc00}Stash both the knife and the ties in the drain{/color}) ({color=#33cc00}Look to the right and open the door{/color}) (Use The Rest Button)\nDay 3: Any Choices To Remain Alive\nNight 3: ({color=#33cc00}Look down and open the drain on the floor to retrieve the knife and ties{/color}) ({color=#33cc00}Look to the right and open the door{/color}) ({color=#33cc00}Use the zip ties{/color}) ({color=#33cc00}Torture him{/color}) (Twist the knife)"),("Intro: Any Choices Work\nNight Zero: Any Choices Work\nDay 1: Any Choices To Remain Alive\nNight 1: ({color=#33cc00}Look in the top left corner of the screen{/color}) ({color=#33cc00}Stay quiet{/color}) ({color=#33cc00}Use the hands button repeatedly until you get free{/color}) ({color=#33cc00}Search the drawer on the right to get the knife{/color}) ({color=#33cc00}Use Rest button{/color})\nDay 2: Any Choices: Any Choices To Remain Alive\nNight 2:  ({color=#33cc00}'Who are you?'{/color}) ({color=#33cc00}'Are you... like me, then?'{/color}) ({color=#33cc00}'How did you end up like this?'{/color}) ({color=#33cc00}'Thank you, Ren.'{/color}) ({color=#33cc00}Search the left hand drawer in the basement and take the ties{/color}) ({color=#33cc00}Look down and open the drain on the floor{/color}) ({color=#33cc00}Stash both the knife and the ties in the drain{/color}) ({color=#33cc00}Look to the right and open the door{/color}) (Use The Rest Button)\nDay 3: Any Choices To Remain Alive\nNight 3: ({color=#33cc00}Look down and open the drain on the floor to retrieve the knife and ties{/color}) ({color=#33cc00}Look to the right and open the door{/color}) ({color=#33cc00}Use knife{/color}) ({color=#33cc00}Struggle Event: Succeed{/color})"),("Intro: Any Choices Work\nNight Zero: Any Choices Work\nDay 1: Any Choices To Remain Alive\nNight 1: (Use the Rest Button)\nDay 2: Any Choices To Remain Alive\nNight 2: (Use the Rest Button)\nDay 3: Any Choices To Remain Alive\nNight 3: (Use the Rest Button)\nExtra Note: Act in a consistent way, you don't want to surprise Strade. You must also keep his heart meter from becoming bloody"),("Intro: Any Choices Work\nNight Zero: Any Choices Work\nDay 1: Any Choices To Remain Alive\nNight 1: ({color=#33cc00}Look in the top left corner of the screen{/color}) ({color=#33cc00}Stay quiet{/color}) ({color=#33cc00}Use the hands button repeatedly until you get free{/color}) ({color=#33cc00}Search the drawer on the right to get the knife{/color}) ({color=#33cc00}Use Rest button{/color})\nDay 2: Any Choices: Any Choices To Remain Alive\nNight 2:  ({color=#33cc00}'Who are you?'{/color}) ({color=#33cc00}'Are you... like me, then?'{/color}) ({color=#33cc00}'How did you end up like this?'{/color}) ({color=#33cc00}'Thank you, Ren.'{/color}) ({color=#33cc00}Look down and open the drain on the floor{/color}) ({color=#33cc00}Stash the knife in the drain{/color}) (Use The Rest Button)\nDay 3: Any Choices To Remain Alive\nNight 3: ({color=#33cc00}Look down and open the drain on the floor to retrieve the knife{/color}) ({color=#33cc00}Look to the left and go up the stairs{/color}) ({color=#33cc00}Knock on the door for help{/color})"),("Intro: ('Um, do I know you?') ('... ___.') ('No thanks.') ('Yeah.') ('I said I don't want one.') ('Engineering?') (Push his arm away) (Scream) ({color=#33cc00}Attack him{/color}) (Get away from him) ({color=#33cc00}Resist him{/color})\nNight Zero: (Scream for help) ('...') (Let him go) (Scream at the other voice for help)\nDay 1: ('Is that all you got?') ({color=#33cc00}Struggle{/color}) ({color=#33cc00}'I'll do anything you want!'{/color}) ({color=#33cc00}'Okay. I'll do it.'{/color}) ({color=#33cc00}Obey him{/color}) ({color=#33cc00}Forget about it{/color})"),("Intro: ('Um, do I know you?') ('... ___.') ('No thanks.') ('Yeah.') ('I said I don't want one.') ('Engineering?') (Push his arm away) (Scream) ({color=#33cc00}Attack him{/color}) (Get away from him) ({color=#33cc00}Resist him{/color})\nNight Zero: (Scream for help) ('...') (Let him go) (Scream at the other voice for help)\nDay 1: ('Is that all you got?') ({color=#33cc00}Stay still{/color}) ({color=#33cc00}'I'll do anything you want!'{/color}) ({color=#33cc00}'Okay. I'll do it.'{/color}) ({color=#33cc00}Attack him{/color}) ({color=#33cc00}'No, please don't...'{/color}) ({color=#33cc00}'The needle...'{/color}) (Refuse to answer) (Ignore it) (Say nothing) ({color=#33cc00}Use the hands button repeatedly until you get free{/color}) ({color=#33cc00}Look in the upper left cabinet{/color})"),("Intro: ({color=#33cc00}'Um, do I know you?'{/color}) ({color=#33cc00}'... ___.'{/color}) ({color=#33cc00}Say nothing{/color}) ('Yeah.') ('No thanks. I'm good.') ({color=#33cc00}Stay silent{/color}) ({color=#33cc00}'I think I've had enough.'{/color}) (Push his arm away) ({color=#33cc00}Remain silent{/color}) (Relax and do as he says) (Let him do it) (Sit down on the floor)\nNight Zero: ({color=#33cc00}Don't answer him{/color}) ({color=#33cc00}'...'{/color}) (Let him go) (Try to get some rest)\nDay 1: ({color=#33cc00}Try not to react{/color}) (Stay still) (Prepare yourself) ({color=#33cc00}Say nothing{/color})"),("Intro:  ({color=#33cc00}(Lie) 'Yeah, they should be here soon.'{/color}) ({color=#33cc00}'Oh, I'm ___.'{/color}) ({color=#33cc00}'Really? Thanks!'{/color}) ({color=#33cc00}'Uh, no. I was just trying to get home before the rain.'{/color}) ({color=#33cc00}(Flirt) 'Are you trying to get me drunk..?'{/color}) ({color=#33cc00}'Engineering?'{/color}) ({color=#33cc00}'I think I've had enough.'{/color}) ({color=#33cc00}Push his arm away{/color}) (Beg) ({color=#33cc00}Attack him{/color}) ({color=#33cc00}Get away from him{/color}) (Sit down on the floor)\nNight Zero: ({color=#33cc00}Scream for help{/color}) ('Tomorrow!?') ({color=#33cc00}'Wait!'{/color}) ({color=#33cc00}Beg to be let go{/color}) (Try to get some rest)\nDay 1: ({color=#33cc00}Cry{/color}) ({color=#33cc00}Stay still{/color}) ({color=#33cc00}'WAIT!'{/color}) ({color=#33cc00}'No, please don't...'{/color}) ({color=#33cc00}Start crying{/color}) ({color=#33cc00}'Of my stab wounds!?'{/color}) ({color=#33cc00}Lean into it{/color}) ({color=#33cc00}'Wait! I still have questions!'{/color})\nNight 1: ({color=#33cc00}Look into the upper left corner{/color}) ({color=#33cc00}'Hey!'{/color}) ({color=#33cc00}Lie{/color}) ({color=#33cc00}'I saw a spider'{/color})\nDay 2: ({color=#33cc00}'Uh... Sure...'{/color}) ({color=#33cc00}Eat the bar quickly{/color}) ({color=#33cc00}'Um... Thank you.'{/color}) ({color=#33cc00}'I choose you letting me go!'{/color}) ({color=#33cc00}Choose the drill{/color}) ({color=#33cc00}'I don't know!'{/color})"),("Intro:  ({color=#33cc00}(Flirt) 'Yeah, I think I was waiting for you!'{/color}) ({color=#33cc00}'I'm ___, it's nice to meet you!{/color}) ({color=#33cc00}'Really? Thanks!'{/color}) ({color=#33cc00}'Nah, I was just wandering around. Getting some shopping done.'{/color}) ({color=#33cc00}(Flirt) 'Are you trying to get me drunk..?'{/color}) ({color=#33cc00}'Really? That's interesting!'{/color}) ({color=#33cc00}'Keep em' coming!'{/color}) ({color=#33cc00}'Woah! Aren't we moving a little fast?'{/color}) ({color=#33cc00}Lick his hand{/color}) ({color=#33cc00}Let him do it{/color}) (Sit down on the floor)\nNight Zero: ('Is that a trick question?') ('Tomorrow!?') (Let him go) (Try to get some rest)\nDay 1: ({color=#33cc00}Cry{/color}) ({color=#33cc00}Stay still{/color}) ({color=#33cc00}'What happened to 'going slow'!?'{/color}) ({color=#33cc00}'No, please don't...'{/color}) ({color=#33cc00}Start crying{/color}) ({color=#33cc00}'What did you call me?'{/color}) ({color=#33cc00}(Blush) 'Oh...'{/color}) ({color=#33cc00}Lean into it{/color}) ({color=#33cc00}'Don't leave me!'{/color})\nNight 1: ({color=#33cc00}Look into the upper left corner{/color}) ({color=#33cc00}'Hey!'{/color}) ({color=#33cc00}Lie{/color}) ({color=#33cc00}'I saw a spider'{/color})\nDay 2: ({color=#33cc00}'Uh... Sure...'{/color}) ({color=#33cc00}Eat the bar quickly{/color}) ({color=#33cc00}'Um... Thank you.'{/color}) ({color=#33cc00}'You can do whatever you want to me...'{/color}) ({color=#33cc00}Choose the drill{/color}) ({color=#33cc00}'I don't know!'{/color})"),("Intro: Any Choices Work\nNight Zero: Any Choices Work\nDay 1: Any Choices To Remain Alive\nNight 1: ({color=#33cc00}Look in the top left corner of the screen{/color}) ({color=#33cc00}Stay quiet{/color}) ({color=#33cc00}Use the hands button repeatedly until you get free{/color}) ({color=#33cc00}Search the drawer on the right to get the knife{/color}) ({color=#33cc00}Use Rest button{/color})\nDay 2: Any Choices: Any Choices To Remain Alive\nNight 2:  ({color=#33cc00}'Who are you?'{/color}) ({color=#33cc00}'Are you... like me, then?'{/color}) ({color=#33cc00}'How did you end up like this?'{/color}) ({color=#33cc00}'Thank you, Ren.'{/color}) ({color=#33cc00}Search the left hand drawer in the basement and take the ties{/color}) ({color=#33cc00}Look down and open the drain on the floor{/color}) ({color=#33cc00}Stash both the knife and the ties in the drain{/color}) ({color=#33cc00}Look to the right and open the door{/color}) (Use The Rest Button)\nDay 3: Any Choices To Remain Alive\nNight 3: ({color=#33cc00}Look down and open the drain on the floor to retrieve the knife and ties{/color}) ({color=#33cc00}Look to the right and open the door{/color}) ({color=#33cc00}Use zip ties{/color}) ({color=#33cc00}Kill him{/color})"),("Intro: Any Choices Work\nNight Zero: Any Choices Work\nDay 1: Any Choices To Remain Alive\nNight 1: ({color=#33cc00}Look in the top left corner of the screen{/color}) ({color=#33cc00}Stay quiet{/color}) ({color=#33cc00}Use the hands button repeatedly until you get free{/color}) ({color=#33cc00}Search the drawer on the right to get the knife{/color}) ({color=#33cc00}Use Rest button{/color})\nDay 2: Any Choices: Any Choices To Remain Alive\nNight 2:  ({color=#33cc00}'Who are you?'{/color}) ({color=#33cc00}'Are you... like me, then?'{/color}) ({color=#33cc00}'How did you end up like this?'{/color}) ({color=#33cc00}'Thank you, Ren.'{/color}) ({color=#33cc00}Search the left hand drawer in the basement and take the ties{/color}) ({color=#33cc00}Look down and open the drain on the floor{/color}) ({color=#33cc00}Stash both the knife and the ties in the drain{/color}) ({color=#33cc00}Look to the right and open the door{/color}) (Use The Rest Button)\nDay 3: Any Choices To Remain Alive\nNight 3: ({color=#33cc00}Look down and open the drain on the floor to retrieve the knife and ties{/color}) ({color=#33cc00}Look to the right and open the door{/color}) ({color=#33cc00}Use zip ties{/color}) ({color=#33cc00}Spare him{/color}) ('Ren! He's tied up, we can get out of here!') ({color=#33cc00}Struggle Event: Succeed{/color})"),("There are many ways to get this ending. In vague terms, you must surprise Strade twice by building up his expectation of your personality and then subverting it. Then you must get to Day 4 with Strade's Heart Meter relatively high (at least some red) but not bloody.\n\nIntro: ({color=#33cc00}'No, I just came in to escape that rain.'{/color}) ({color=#33cc00}'Oh, I'm ___.'{/color}) ({color=#33cc00}'Oh, uh... I'm good, actually.'{/color}) ({color=#33cc00}'Yeah.'{/color}) ({color=#33cc00}'No thanks. I'm good.'{/color}) ('Engineering?') ({color=#33cc00}Keep pace with him{/color}) ({color=#33cc00}Cry{/color}) ({color=#33cc00}Relax and do as he says{/color}) ({color=#33cc00}Let him do it{/color}) ({color=#33cc00}Sit down on the floor{/color})\nNight Zero: ({color=#33cc00}(Lie) 'Yes...'{/color}) ('...') ({color=#33cc00}'Wait!'{/color}) ({color=#33cc00}Beg to be let go{/color}) ({color=#33cc00}Try to get some rest{/color})\nDay 1: ({color=#33cc00}Cry{/color}) ({color=#33cc00}Stay Still{/color}) ({color=#33cc00}Prepare yourself{/color}) ({color=#33cc00}Say nothing{/color}) ({color=#33cc00}'Of my stab wounds!?'{/color}) ({color=#33cc00}Lean into it{/color}) ({color=#33cc00}'Don't leave me!'{/color})\nNight 1: ({color=#33cc00}Use the hands button repeatedly until you get free{/color}) ({color=#33cc00}Search the drawer on the right to get the knife{/color}) ({color=#33cc00}Look in the mini-fridge to your right{/color}) ({color=#33cc00}Eat it{/color}) ({color=#33cc00}Look left and go up the stairs{/color}) ({color=#33cc00}Answer miserably{/color}) ('It's okay...')\nDay 2: ({color=#33cc00}'Uh... Sure...'{/color}) ({color=#33cc00}Eat the bar quickly{/color}) ({color=#33cc00}'Um... Thank you.'{/color}) (Wait quietly) ({color=#33cc00}Choose the drill{/color}) ({color=#33cc00}'I don't know!'{/color}) (Relax) ({color=#33cc00}Cry{/color}) (Let him work)\nNight 2: (Use the Rest button)\nDay 3: ({color=#33cc00}'It really hurts...'{/color}) ({color=#33cc00}Stay still{/color}) ('Scared!') ({color=#33cc00}Struggle Event: Succeed{/color}) ({color=#33cc00}Use the Rest Button{/color})\nDay 4: Any Choices")]
    vbox:
        xfill True
        label "Endings"
        text _("[lenendings] out of 21 endings unlocked. You've died [persistent.deathcounter] times!")
        null height 20
        vpgrid:
            cols 3
            spacing 15
            allow_underfull True

            transclude
            for ending in allendings:
                $ ending_name = ending[0]
                $ ending_type = ending[1]
                $ ending_hint = allhints[endingid]
                $ ending_walkthrough = allwalkthroughs[endingid]
                if ending_name not in persistent.endings:
                    if (persistent.deathnames[endingid]) != 1:
                        $ ending_name = "???"
                    $ deathlabelstyle = "deathlabel_no"
                    if ending_type == 0:
                        $ deathframestyle = "deathholder_death_no"
                    else:
                        $ deathframestyle = "deathholder_life_no"
                else:
                    $ deathlabelstyle = "deathlabel_yes"
                    if ending_type == 0:
                        $ deathframestyle = "deathholder_death_yes"
                    else:
                        $ deathframestyle = "deathholder_life_yes"

                frame style deathframestyle:
                    text (ending_name) style deathlabelstyle
                    if ending_name == "???":
                        textbutton "Unlock Ending Name -1 {image=images/UI/deathtoken_tiny.png}" action If(persistent.deathtokens >= 1, true=Confirm("Spend 1 Death Token to show the ending name?", [SetVariable("persistent.deathtokens", persistent.deathtokens - 1),SetDict(persistent.deathnames, endingid, 1),Function(savepersistent)], no=None, confirm_selected=False), false=Show('okmessage',message="You don't have any Death Tokens!\nTry dying some more!")) style "unlockname"
                    else:
                        if ending_name in persistent.endings or (persistent.deathhints[endingid]) == 1:
                            textbutton "Read Hint" action Show('okmessage',message="Hint:\n" + ending_hint) style "unlockhint"
                        else:
                            textbutton "Unlock Hint -3 {image=images/UI/deathtoken_tiny.png}" action If(persistent.deathtokens >= 3, true=Confirm("Spend 3 Death Tokens to get a hint?", [SetVariable("persistent.deathtokens", persistent.deathtokens - 3),SetDict(persistent.deathhints, endingid, 1),Function(savepersistent)], no=None, confirm_selected=False), false=Show('okmessage',message="You don't have 3 Death Tokens!\nTry dying some more!")) style "unlockhint"
                        text "|" style "unlockseparator"
                        if ending_name in persistent.endings or (persistent.deathwalkthroughs[endingid]) == 1:
                            textbutton "Read Walkthrough" action Show('okmessage',message="Walkthrough:\n[[ {color=#33cc00}Green choices are necessary{/color}, White choices are optional ]\n" + ending_walkthrough) style "unlockwalkthrough"
                        else:
                            textbutton "Unlock Walkthrough -5 {image=images/UI/deathtoken_tiny.png}" action If(persistent.deathtokens >= 5, true=Confirm("Spend 5 Death Tokens to get a full walkthrough?", [SetVariable("persistent.deathtokens", persistent.deathtokens - 5),SetDict(persistent.deathwalkthroughs, endingid, 1),Function(savepersistent)], no=None, confirm_selected=False), false=Show('okmessage',message="You don't have 5 Death Tokens!\nTry dying some more!")) style "unlockwalkthrough"

                $ endingid += 1

style deathholder:
    xsize 329
    ysize 57
    top_padding 4
    right_padding 40
style deathholder_death_yes is deathholder:
    background "images/UI/deathholder_death_yes.png"
style deathholder_death_no is deathholder:
    background "images/UI/deathholder_death_no.png"
style deathholder_life_yes is deathholder:
    background "images/UI/deathholder_life_yes.png"
style deathholder_life_no is deathholder:
    background "images/UI/deathholder_life_no.png"
style deathlabel:
    font "images/fonts/BravoRG.otf"
    size 25
    xalign 0.5
style deathlabel_yes is deathlabel:
    color "#33cc00"
style deathlabel_no is deathlabel:
    color "#333333"
style unlockname:
    xalign 0.5
    ypos 30
style unlockhint is unlockname:
    xalign 1.0
    xoffset -160
style unlockwalkthrough is unlockname:
    xalign 0.0
    xoffset 160
style unlockname_text:
    font "images/fonts/BravoRG.otf"
    size 20
    xalign 0.5
    color "#cccccc"
    hover_color "#33cc00"
style unlockhint_text is unlockname_text
style unlockwalkthrough_text is unlockname_text
style unlockseparator:
    font "images/fonts/BravoRG.otf"
    size 20
    xalign 0.5
    color "#ffffff"
    yoffset 28

screen photos():
    $ g = Gallery()
    $ g.transition = quickdissolve
    $ g.idle_border = "gui/button/gallery_border_idle.png"
    $ g.hover_border = "gui/button/gallery_border_hover.png"
    $ g.button("screenshotmissing")
    $ g.image("screenshotmissing")


    $ photonumber = len(persistent.screenshots)
    vbox:
        xfill True
        label "Photos"
        text _("[photonumber]/100") style "photo_number"
        textbutton _("Delete all Photos") action Confirm("Are you sure?\nThis will delete ALL of your screenshots.", yes=Function(destroy_all_photos)) style "photo_wipe_button"
        null height -50
        text _("You can take Photos with the {image=tinycamera} button or by pressing the 'S' key!")
        null height 20
        if len(persistent.screenshots) == 0:
            text _("It seems like you haven't taken any Photos yet!")
        vpgrid:
            cols 4
            spacing 15
            allow_underfull True
            mousewheel True
            draggable True
            pagekeys True
            xsize 1050
            left_margin 35

            for photo in persistent.screenshots:
                $ photopath = photo[-37:]
                $ photothumb = photopath[:-4] + "_thumb.png"
                $ g.button(photopath)
                $ g.image(photopath)
                $ g.transform(fittogallery)
                if renpy.loadable(photopath):
                    hbox:
                        xsize 220
                        ysize 136
                        hbox:
                            xsize 200
                            ysize 116
                            add g.make_button(photopath, photothumb, xalign=0.5, yalign=0.5, top_margin=10)
                        imagebutton auto "images/UI/savedelete_%s.png" action Confirm("Delete Photo?",Function(PhotoDelete,photo=photo)):
                            style "photo_delete_button"
                else:
                    hbox:
                        xsize 220
                        ysize 136
                        hbox:
                            xsize 200
                            ysize 116
                            add g.make_button("screenshotmissing", "screenshotmissing_thumb", xalign=0.5, yalign=0.5, top_margin=10)
                        imagebutton auto "images/UI/savedelete_%s.png" action Confirm("Delete Photo?",Function(PhotoDelete,photo=photo)):
                            style "photo_delete_button"


style photo_delete_button:
    ypos 0
    xpos 0
    yoffset -5
    xoffset -20
style photo_wipe_button:
    xpos 0
    ypos 0
    yoffset -75
    xoffset 870
style photo_number:
    xpos 0
    ypos 0
    yoffset -30
    xoffset 10
    font "images/fonts/BravoRG.otf"
    size 30


screen conceptart():
    $ g = Gallery()
    $ g.transition = quickdissolve

    vbox:
        xfill True





        if len(persistent.conceptarthave) == len(conceptart):
            label "Concept Art"
        else:
            null height 20
            label "Concept Art - " + str(len(persistent.conceptarthave)) + "/" + str(len(conceptart)) + " Unlocked"
            imagebutton idle "images/UI/button_conceptunlock_idle.png" hover "images/UI/button_conceptunlock_hover.png" action If(persistent.deathtokens >= 3, true=Confirm("Spend 3 Death Tokens to unlock a random piece of Concept Art?", [SetVariable("persistent.deathtokens", persistent.deathtokens - 3),Show("unlockanim"),Function(conceptartgive)], no=None, confirm_selected=False), false=Show('okmessage',message="You need 3 Death Tokens!\nTry dying some more!")) style "conceptunlockbutton"
            null height -20
        if len(persistent.conceptarthave) == 0:
            null height 190
            text "You don't have any Concept Art unlocked yet!\nYou can exchange 3 Death Tokens for a random piece of Concept Art with the button in the upper right."
        vpgrid:
            cols 4
            spacing 15
            allow_underfull True
            mousewheel True
            draggable True
            pagekeys True
            xsize 1050
            left_margin 35
            bottom_margin 50

            for pic in persistent.conceptarthave:
                $ picpath = "images/UI/" + pic + ".png"
                $ picthumb = "images/UI/" + pic + "_thumb.png"
                $ g.button(picpath)
                $ g.image("pitchblack",picpath)
                hbox:
                    xsize 220
                    ysize 136
                    hbox:
                        xsize 200
                        ysize 116
                        add g.make_button(picpath, picthumb, xalign=0.5, yalign=0.5, top_margin=10, style="conceptthumb")







style conceptthumb:
    padding (5,5,5,5)
    background Frame("gui/button/gallery_border_idle.png", 1, 1)
    hover_background Frame("gui/button/gallery_border_hover.png", 1, 1)
style conceptunlockbutton:
    xanchor 1.0
    xpos 1025
    ypos -48
style lock:
    xalign 0.5
    yalign 0.5
    xsize 246
    ysize 247
screen unlockanim():
    modal True
    add "pitchblack":
        ysize 20000
        xsize 20000
        alpha 0.5
    add "lock_selected"
    timer 0.5 action Hide()
screen characters():
    vbox:
        xfill True
        hbox:
            spacing 100
            xalign 0.5
            if persistent.biostradeunlock:
                button:
                    idle_background "images/UI/cbio_stradebutton_unlocked.png"
                    hover_background "images/UI/cbio_stradebutton_unlocked_hover.png"
                    action SetScreenVariable("unlockable_page", "stradebio")
                    style "cbio_button"
            else:
                button:
                    idle_background "images/UI/cbio_stradebutton_locked.png"
                    hover_background "images/UI/cbio_stradebutton_locked_hover.png"
                    action If(persistent.deathtokens >= 10, true=Confirm("Spend 10 Death Tokens to unlock Strade's character bio?", [SetVariable("persistent.deathtokens", persistent.deathtokens - 10),Show("unlockanim"),SetVariable("persistent.biostradeunlock",True)], no=None, confirm_selected=False), false=Show('okmessage',message="You need 10 Death Tokens!\nTry dying some more!"))
                    style "cbio_button"
            if persistent.rendiscovered:
                if persistent.biorenunlock:
                    button:
                        idle_background "images/UI/cbio_renbutton_unlocked.png"
                        hover_background "images/UI/cbio_renbutton_unlocked_hover.png"
                        action SetScreenVariable("unlockable_page", "renbio")
                        style "cbio_button"
                else:
                    button:
                        idle_background "images/UI/cbio_renbutton_locked.png"
                        hover_background "images/UI/cbio_renbutton_locked_hover.png"
                        action If(persistent.deathtokens >= 10, true=Confirm("Spend 10 Death Tokens to unlock Ren's character bio?", [SetVariable("persistent.deathtokens", persistent.deathtokens - 10),Show("unlockanim"),SetVariable("persistent.biorenunlock",True)], no=None, confirm_selected=False), false=Show('okmessage',message="You need 10 Death Tokens!\nTry dying some more!"))
                        style "cbio_button"
            else:
                button:
                    background "images/UI/cbio_renbutton_hidden.png"
                    style "cbio_button"
style cbio_button:
    xalign 0.5
    top_margin 120
    xsize 224
    ysize 357
screen stradebio():
    vbox:
        xfill True
        label "Character Bio: Strade"
    hbox:
        vbox style "bioleft":
            text "Age: 34" style "biotext"
            text "Height: 5'8\"" style "biotext"
            null height 20
            text "Favourite Foods: Underseasoned Medium Rare Steak, Roasted Tomatoes, Cheap Lager" style "biotext"
            text "Hobbies: Tinkering/Developing torture devices, Making and sometimes streaming snuff videos, Fixing things for neighbours, Attending local community events" style "biotext"
            text "Deepest fear: Immobilization/Restriction of Physical Freedom" style "biotext"
            null height 20
            text "Strade's actual origins and birth name are unknown. His family status is unknown, although he claims he had a normal and happy childhood. He lived in Germany for a long time and studied engineering very successfully, but eventually a string of increasingly disturbing patent attempts and suspicion for homicides began to catch up with him. He was caught and nearly brought to justice, but an unknown and very powerful political entity offered him a new life, new name, and second chance in exchange for some of his 'weapon' patents. He was relocated to Canada and inserted into federal data as a fully-immigrated tax-paying citizen. Here he's stayed, for the last few years." style "biotext"
        vbox style "bioright":
            add "images/UI/bioportrait_strade.png"
screen renbio():
    vbox:
        xfill True
        label "Character Bio: Ren"
    hbox:
        vbox style "bioleft":
            text "Age: 19" style "biotext"
            text "Height: 5'1\"" style "biotext"
            null height 20
            text "Favourite Foods: Bacon, Chicken Hearts, Chocolate (although it upsets his stomach)" style "biotext"
            text "Hobbies: Watching anime, Arguing online, Long baths with a lot of nice products" style "biotext"
            text "Deepest fear: Abandonment" style "biotext"
            null height 20
            text "Beastkin: Extremely secretive people with animal characteristics. Their mythology states that every genetic line of beastkin started with a human and an animal who made a 'promise to walk together'." style "biotext"
            null height 20
            text "Ren's origins are somewhat mysterious, but before he met Strade he mostly kept to himself. Keeping his beastkin identity hidden was a convenient reason to stay inside and spend most of his time on the internet. Ren was abducted from a bar in a similar fashion to you, after a potential date he met online never showed up." style "biotext"
        vbox style "bioright":
            add "images/UI/bioportrait_ren.png"
screen memelordmode():
    vbox:
        xfill True
        if persistent.memelordmode:
            null height 240
            label "Memelord Mode has been unlocked!"
            text "To play Memelord Mode, start a new game and select 'On' under the Memelord Mode choice"
        else:
            if len(persistent.endings) >= 21:
                null height 150
                button:
                    idle_background "lock_idle"
                    hover_background "lock_hover"
                    action If(persistent.deathtokens >= 50, true=Confirm("Spend 50 Death Tokens to unlock Memelord Mode?", [SetVariable("persistent.deathtokens", persistent.deathtokens - 50),Show("unlockanim"),SetVariable("persistent.memelordmode",True)], no=None, confirm_selected=False), false=Show('okmessage',message="You need 50 Death Tokens!\nTry dying some more!"))
                    style "lock"
            else:
                null height 150
                button:
                    idle_background "lock_idle"
                    hover_background "lock_hover"
                    action Show('okmessage',message="You need to get every ending and pay 50 death tokens to unlock Memelord Mode!\nTry getting all the endings first!")
                    style "lock"
screen authornote():
    vbox:
        xfill True
        label "Some words from the author:"
        null height 20
        vpgrid:
            cols 1
            spacing 0
            allow_underfull True
            mousewheel True
            draggable True
            pagekeys True
            xfill True
            right_margin 20
            vbox:
                if meme:
                    text "I think I could have turned out normal if they kept making viva pinata games." style "authortext"
                else:
                    text "Hello! I'm Gatobob, the person who made this game. I apologize for breaking social conduct a bit here, I know my place is behind the curtain- but I wanted to offer a {s}confession{/s} {s}manifesto{/s} perspective." style "authortext"
                    null height 20
                    text "I know there's a lot of curiosity or maybe even mystique around what I do. Or more specifically, what I've done on purpose in making this game. Why would anyone do this?" style "authortext"
                    null height 20
                    text "My answer to that has changed a lot over the years. The first answer was really simple. I wanted the content, no one else was making it, so I made it myself. I remember seeing a long blog/review sort of post describing the 'bad ending' on a Japanese visual novel that I didn't have access to. In this bad ending, the male 'love interest' put the player character in a cage and kept her- and then the story ended. I had an explosion of emotions. 'That's so hot!' 'But why did it have to end? It was just getting good.' It seemed to me like the stories I wanted were only to be hinted at and alluded to. Not actually spoken." style "authortext"
                    null height 20
                    text "So I started drawing pictures. I made an alternate blog to hide my shame, and I posted my art. I knew very well that what I was doing was taboo. I could understand that this indulgence for myself was a symbol or reminder of pain, oppression, and crime to others. I did it anyway, because my own shame had reached a critical breaking point. Posting my art became self destruction. My desires weren't going away and weren't being met, and I was failing to integrate with society anyway. I think I felt like I had nothing to lose." style "authortext"
                    null height 20
                    text "My self destruction started slow, but it would grow exponentially. I screamed my shameful art onto the internet, I became friends with a sadist to 'meet my masochistic needs', I drank myself into oblivion, and eventually I delved into self harm, mixing prescription drugs with shit I bought on the internet. This is around the time I made those old Boyfriend to Death games." style "authortext"
                    null height 20
                    text "I was spiraling. As it turns out, sadists and masochists are not two ends of some forbidden extra gender binary. Sadists just want to make someone suffer, and I... didn't actually want to be in pain. I wanted to cry and scream, I wanted to express the pain I was already feeling- without the social cost of derision or abandonment. I wanted my needs met and I couldn't figure out how to do it, because I wasn't honest with myself about what I really wanted." style "authortext"
                    null height 20
                    text "I hit rock bottom. The surprising success of the games I worked on was just background noise to me. I had a drug induced psychotic break, I ditched the sadist, and I got divorced. I thought pretty seriously about killing myself." style "authortext"
                    null height 20
                    text "I ground myself into dust and I still didn't have any answers. Why did I do any of that? And why do so many people like those games?" style "authortext"
                    null height 20
                    text "The first step was therapy. I had emergency counselling at first, then a psychiatrist and finally some sessions with a therapist. I found out that I had two serious- but fixable- problems. I didn't recognize my own emotions, and I held a deep, subconscious hatred of myself." style "authortext"
                    null height 20
                    text "One advantage of hitting rock bottom is the liberation of realizing you can throw anything out. I didn't need to cling to anything in my old identity, because I knew it wasn't working for me. I was able to toss the cringe of making a list of ten nice things about myself and saying them in the mirror twice a day. I was able to argue with the voice in my head that put me down. And I was able to start asking myself sincerely and without judgment- what I was feeling." style "authortext"
                    null height 20
                    text "It took over a year to even start to feel okay. But I started to feel more than okay, I was treading new ground now. As I made a habit of listening for my own feelings, I began to know myself. In knowing myself, I began to become comfortable with myself. I found my own company becoming reliable, even pleasant, rather than terrifying and contemptuous." style "authortext"
                    null height 20
                    text "Without my own buzzing screaming shame and fear, I was finally able to really listen to other people too. I repaired old relationships and fostered new ones. I was connecting with people in ways I wasn't able to before." style "authortext"
                    null height 20
                    text "But where does that leave the horrorporn? Why am I still making these games?" style "authortext"
                    null height 20
                    text "It was time to come to terms with that. I used my new skills and I really listened to people, without judgment." style "authortext"
                    null height 20
                    text "They told me that my games helped them feel comfortable. Some people told me that they had experienced serious trauma, and that my games gave them a space to explore dark concepts safely. Some people told me that being able to control the game- the pace, the choices, even whether it was on or off, gave them a sense of control over their own experience. For others, the reason was simple and inexplicable. They told me that these violent and transgressive stories helped them feel relaxed and able to enjoy their own sexuality. All of these people inspired me to look inside myself for my own answers." style "authortext"
                    null height 20
                    text "I looked at my own inner shame without judging myself, and I was able to come up with some answers." style "authortext"
                    null height 20
                    text "I wanted to be desired, but I knew wanting to be desired was shameful. I wanted sex, but I knew wanting sex was shameful. I wanted to be the center of attention, I wanted someone to find me interesting, I wanted to be examined and appraised and found to be the highest quality- but all of that is so shameful." style "authortext"
                    null height 20
                    text "In a story where we get to experience these things, but in a scenario where we have not consented to it, we are freed of those shames. By dropping the 'want' in this fantasy, the fear of not being enough, not doing it right, rejection- it all melts away. It's a temporary escape from the shame, a way to taste desire which has become, for one reason or another, unaccessible through other means." style "authortext"
                    null height 20
                    text "I finally knew why I was doing this." style "authortext"
                    null height 20
                    text "Before I go on, I do want to caution any reader that the opposing side to this still exists. While this media may offer some of us anxious and wanting sexual deviants a relaxing escape, it is still so similar and reminiscent of horrible real life crimes. To some, the symbol precedes the purpose, and I don't believe they are wrong. What media means to any of us is personal and individual." style "authortext"
                    null height 20
                    text "I have been faced with the weighty decision of continuing my work. I must consider the people who tell me that my work has given them enough comfort and courage to continue. I must also consider the people who have been harmed unimaginably and may be cruelly reminded of their pain by my work. I must even consider the people who mistake my work as a celebration of real life crimes." style "authortext"
                    null height 20
                    text "I would like to tell you that I've weighed them all and come to a rock solid democratic decision. But that's not true. I don't understand how everyone else feels. I won't ever know the real value of my work to people." style "authortext"
                    null height 20
                    text "I don't get to have those answers. I can only look inside myself and see... This is what I'm good at and it's what I like to do. I found a place for myself in this world, and because it's not well-trodden, I don't get to know if it's justified." style "authortext"
                    null height 20
                    text "I don't know much. In fact, if you take all there is to know, I think you could reasonably round down and say I don't know anything at all. I wrote all of this just to give people a tiny window into this weird world through my eyes. I hope that window is comforting, and that some people may feel less alone." style "authortext"
                    null height 100
style bioleft:
    xsize 650
    yoffset 85
    left_padding 20
    right_padding 20
    text_align 0.0
    xalign 0.0
style bioright:
    xsize 322
    xoffset 50
    yoffset 40
style biotext:
    font "images/fonts/BravoRG.otf"
    xalign 0.0
    text_align 0.0
    size 25
style authortext is biotext:
    font "images/fonts/OpenDyslexic-Regular.otf"
    size 18
screen musicgallery():
    vbox:
        xfill True
        label "Music Gallery"
        text _("Not Constructed Yet")
init python:
    mr = MusicRoom(channel=u'music', fadeout=0.0, fadein=0.0, loop=True, single_track=False, shuffle=False, stop_action=None)

    mr.add("audio/music_mainmenu.ogg")
    mr.add("audio/music_credits.ogg")
    mr.add("audio/music_death.ogg")
    mr.add("audio/music_survival_clean.ogg")
    mr.add("audio/music_survival_chained.ogg")
    mr.add("audio/music_survival_bloody.ogg")
    mr.add("audio/music_barmusic.ogg")
    mr.add("audio/music_menu.ogg")
    mr.add("audio/music_basement_night.ogg")
    mr.add("audio/music_suspense_alone.ogg")
    mr.add("audio/music_suspense_strade.ogg")
    mr.add("audio/music_suspense_night.ogg")
    mr.add("audio/music_torture_1.ogg")
    mr.add("audio/music_torture_2.ogg")
    mr.add("audio/music_torture_3.ogg")
    mr.add("audio/music_torture_night_1.ogg")
    mr.add("audio/music_torture_night_2.ogg")
    mr.add("audio/music_torture_night_3.ogg")
    mr.add("audio/music_reversal_1.ogg")
    mr.add("audio/music_reversal_2.ogg")
    mr.add("audio/music_reversal_3.ogg")
    mr.add("audio/music_dream.ogg")
    mr.add("audio/music_dream_2.ogg")
    mr.add("audio/music_ren.ogg")
    mr.add("audio/music_ren_attack.ogg")
    mr.add("audio/music_saw.ogg")
    mr.add("audio/music_torture_combo.ogg")
    mr.add("audio/music_struggle.ogg")
    mr.add("audio/music_shittyloop.ogg")

screen musicgallery():
    default songlistvis = False
    $ spinamount = 0
    $ pulseamount = 1.0
    $ tempo_list = [("audio/music_mainmenu.ogg","160"),("audio/music_credits.ogg","150"),("audio/music_death.ogg","100"),("audio/music_survival_clean.ogg","120"),("audio/music_survival_chained.ogg","105"),("audio/music_survival_bloody.ogg","120"),("audio/music_barmusic.ogg","90"),("audio/music_menu.ogg","105"),("audio/music_basement_night.ogg","139"),("audio/music_suspense_alone.ogg","120"),("audio/music_suspense_strade.ogg","120"),("audio/music_suspense_night.ogg","110"),("audio/music_torture_1.ogg","115"),("audio/music_torture_2.ogg","115"),("audio/music_torture_3.ogg","115"),("audio/music_torture_night_1.ogg","105"),("audio/music_torture_night_2.ogg","105"),("audio/music_torture_night_3.ogg","105"),("audio/music_reversal_1.ogg","140"),("audio/music_reversal_2.ogg","140"),("audio/music_reversal_3.ogg","120"),("audio/music_dream.ogg","110"),("audio/music_dream_2.ogg","90"),("audio/music_ren.ogg","120"),("audio/music_ren_attack.ogg","120"),("audio/music_saw.ogg","100"),("audio/music_torture_combo.ogg","110"),("audio/music_struggle.ogg","125"),("audio/music_shittyloop.ogg","120")]
    for song in tempo_list:
        $ tempo_src = song[0]
        $ tempo_num = int(song[1])
        if renpy.music.get_playing(channel='music') == tempo_src:
            $ pulseamount = 60/tempo_num
    if renpy.music.is_playing(channel='music'):
        if renpy.music.get_pause(channel='music'):
            $ spinamount = 0
            $ pulseamount = 1.0
        else:
            $ spinamount = 360
    else:
        $ spinamount = 0
        $ pulseamount = 1.0
    add "musicroom_spin" at musicroom_spinner(spinamount=spinamount,pulseamount=pulseamount):
        yoffset 30
    vbox:
        xfill True
        window style "songcontrols":
            has hbox
            xalign 0.5
            imagebutton auto "images/UI/music_previous_%s.png" action mr.Previous()
            null width 20
            imagebutton auto "images/UI/music_playpause_%s.png" action mr.TogglePause()
            null width 20
            imagebutton auto "images/UI/music_next_%s.png" action mr.Next()
            null width 50
            imagebutton auto "images/UI/music_loop_%s.png" action mr.ToggleLoop()
            null width 10
            imagebutton auto "images/UI/music_shuffle_%s.png" action mr.ToggleShuffle()
            null width 10
            imagebutton auto "images/UI/music_single_%s.png" action mr.ToggleSingleTrack()
            null width 100
            text "All music was made by Gatobob" style "musicgato"
    vbox:
        if songlistvis:
            xoffset 2000
        else:
            xoffset 50
        text "Songs" style "musicvert" at rotatemusiclabel
        hbox:
            xsize 900
            spacing 0
        $ music_list = [("Words Are Such Gross Machinery", "audio/music_mainmenu.ogg", "3:02", "Main Menu"),("Malignant People Pleaser", "audio/music_credits.ogg", "3:05", "Credits"),("That Which No Longer Serves", "audio/music_death.ogg", "2:34", "Death"),("Chrysalis: Clean", "audio/music_survival_clean.ogg", "2:28", "Survival"),("Chrysalis: Chained", "audio/music_survival_chained.ogg", "2:45", "Survival"),("Chrysalis: Bloody", "audio/music_survival_bloody.ogg", "2:32", "Survival")]
        for song in music_list:
            $ music_name = song[0]
            $ music_file = song[1]
            $ music_time = song[2]
            $ music_purpose = song[3]
            hbox:
                xsize 900
                spacing 5
                hbox:

                    textbutton "[music_name]" action mr.Play(music_file) style "mr_song"
                    text _("   ([music_purpose])") style "mr_src"
                    text _("   [music_time]") style "mr_time"
        text "Loops" style "musicvert" at rotatemusiclabel:
            yoffset 25

        hbox:
            vbox:
                xsize 450
                spacing 0
                $ music_list2 = [("Talking To Strangers", "audio/music_barmusic.ogg", "1", "Bar/Intro Music"),("Void", "audio/music_menu.ogg", "2", "Menu Music"),("My Devices", "audio/music_basement_night.ogg", "3", "Basement Night"),("Fearmonger: Alone", "audio/music_suspense_alone.ogg", "4", "Suspense"),("Fearmonger: Strade", "audio/music_suspense_strade.ogg", "6", "Suspense"),("Fearmonger: Night", "audio/music_suspense_night.ogg", "5", "Suspense"),("Agony: Light", "audio/music_torture_1.ogg", "7", "Torture"),("Agony: Hard", "audio/music_torture_2.ogg", "8", "Torture"),("Agony: Liquid", "audio/music_torture_3.ogg", "9", "Torture"),("Agony Nightcore: Light", "audio/music_torture_night_1.ogg", "10", "Night Torture"),("Agony Nightcore: Hard", "audio/music_torture_night_2.ogg", "11", "Night Torture"),("Agony Nightcore: Liquid", "audio/music_torture_night_3.ogg", "12", "Night Torture")]
                for song in music_list2:
                    $ music_name = song[0]
                    $ music_file = song[1]
                    $ music_time = song[2]
                    $ music_purpose = song[3]
                    hbox:
                        xsize 450
                        spacing 5
                        yoffset -70
                        hbox:

                            textbutton "[music_name]" action mr.Play(music_file) style "mr_song"
                            text _("   ([music_purpose])") style "mr_src"



            vbox:
                xsize 450
                spacing 0
                $ music_list3 = [("Merciless: Light", "audio/music_reversal_1.ogg", "160", "Reversal"),("Merciless: Hard", "audio/music_reversal_2.ogg", "160", "Reversal"),("Merciless: Liquid", "audio/music_reversal_3.ogg", "160", "Reversal"),("Reverie of Despair", "audio/music_dream.ogg", "160", "Nightmare"),("Reverie of Desolation", "audio/music_dream_2.ogg", "160", "Nightmare"),("Adversary", "audio/music_ren.ogg", "160", "Ren's Theme"),("Enemy", "audio/music_ren_attack.ogg", "160", "Ren's Theme: Attack"),("Safety's Off", "audio/music_saw.ogg", "160", "Tablesaw"),("Problematic Mashup", "audio/music_torture_combo.ogg", "160", "Torture: Combo"),("Sometimes Life Gives You QTEs", "audio/music_struggle.ogg", "160", "STRUGGLE!"),("Shitty Loop", "audio/music_shittyloop.ogg", "120", "???")]
                for song in music_list3:
                    $ music_name = song[0]
                    $ music_file = song[1]
                    $ music_time = song[2]
                    $ music_purpose = song[3]
                    hbox:
                        xsize 450
                        spacing 5
                        yoffset -70
                        hbox:
                            textbutton "[music_name]" action mr.Play(music_file) style "mr_song"
                            text _("   ([music_purpose])") style "mr_src"
    imagebutton idle "images/UI/button_musiccontrols.png" hover "images/UI/button_musiccontrols_hover.png" selected_idle "images/UI/button_musiccontrols_selected.png" selected (songlistvis) action ToggleLocalVariable("songlistvis") style "togglemusicvisbutton"
style songcontrols:
    xalign 0.5
    background "#000000"
    top_padding 10
    bottom_padding 10
    xsize 1100
    yoffset 23
    xoffset -20
style togglemusicvisbutton:
    xalign 1.0
    yalign 1.0
    yoffset -20
    xoffset -20
style musicvert:
    font "images/fonts/spectrashell.otf"
    color "#666"
    size 50
    yoffset 100
    xoffset -70
style musicgato:
    font "images/fonts/BravoRG.otf"
    text_align 1.0
    xalign 1.0
    size 25
    color "#666"
    yoffset 5
    xoffset 50
style mr_song:
    font "images/fonts/BravoRG.otf"
    left_padding 25
    background None
    selected_background "images/UI/now_playing.png"
style mr_song_text:
    font "images/fonts/BravoRG.otf"
    size 22
    color "#FFFFFF"
    insensitive_color "#666666"
    selected_color "#33cc00"



style mr_time:
    font "images/fonts/BravoRG.otf"
    size 22
    color "#666666"



style mr_src:
    font "images/fonts/BravoRG.otf"
    size 22
    color "#666666"



screen achievements():

    label "Achievements"
    style_prefix "ach"
    vpgrid:
        cols 4
        xspacing 5
        yspacing 20
        allow_underfull True
        top_margin 70
        hbox:
            if achievement.has("ach_dead_club"):
                add "images/UI/achievement_copper_have.png"
            else:
                add "images/UI/achievement_copper_dont.png"
            vbox:
                if achievement.has("ach_dead_club"):
                    text "DEAD CLUB" style "ach_title_got"
                    text "Die for the first time" style "ach_desc_got"
                else:
                    text "???" style "ach_title"
                    text "Die for the first time" style "ach_desc"
        hbox:
            if achievement.has("ach_soda"):
                add "images/UI/achievement_copper_have.png"
            else:
                add "images/UI/achievement_copper_dont.png"
            vbox:
                if achievement.has("ach_soda"):
                    text "SODA" style "ach_title_got"
                    text "Order soda" style "ach_desc_got"
                else:
                    text "???" style "ach_title"
                    text "Order soda" style "ach_desc"
        hbox:
            if achievement.has("ach_nice"):
                add "images/UI/achievement_copper_have.png"
            else:
                add "images/UI/achievement_copper_dont.png"
            vbox:
                if achievement.has("ach_nice"):
                    text "NICE" style "ach_title_got"
                    text "Get 69 death tokens" style "ach_desc_got"
                else:
                    text "???" style "ach_title"
                    text "Get 69 death tokens" style "ach_desc"
        hbox:
            if achievement.has("ach_sorry"):
                add "images/UI/achievement_copper_have.png"
            else:
                add "images/UI/achievement_copper_dont.png"
            vbox:
                if achievement.has("ach_sorry"):
                    text "SORRY" style "ach_title_got"
                    text "Sorry I wrote that" style "ach_desc_got"
                else:
                    text "???" style "ach_title"
                    text "Sorry I wrote that" style "ach_desc"
        hbox:
            if achievement.has("ach_uno_reverse"):
                add "images/UI/achievement_copper_have.png"
            else:
                add "images/UI/achievement_copper_dont.png"
            vbox:
                if achievement.has("ach_uno_reverse"):
                    text "REVERSE" style "ach_title_got"
                    text "Love him too much" style "ach_desc_got"
                else:
                    text "???" style "ach_title"
                    text "Love him too much" style "ach_desc"
        hbox:
            if achievement.has("ach_photographer"):
                add "images/UI/achievement_copper_have.png"
            else:
                add "images/UI/achievement_copper_dont.png"
            vbox:
                if achievement.has("ach_photographer"):
                    text "PHOTOGRAPHER" style "ach_title_got"
                    text "Take 10 screenshots" style "ach_desc_got"
                else:
                    text "???" style "ach_title"
                    text "Take 10 screenshots" style "ach_desc"
        hbox:
            if achievement.has("ach_dick_move"):
                add "images/UI/achievement_copper_have.png"
            else:
                add "images/UI/achievement_copper_dont.png"
            vbox:
                if achievement.has("ach_dick_move"):
                    text "DICK MOVE" style "ach_title_got"
                    text "Attack Ren" style "ach_desc_got"
                else:
                    text "???" style "ach_title"
                    text "Attack Ren" style "ach_desc"
        hbox:
            if achievement.has("ach_got_away_with_it"):
                add "images/UI/achievement_copper_have.png"
            else:
                add "images/UI/achievement_copper_dont.png"
            vbox:
                if achievement.has("ach_got_away_with_it"):
                    text "GOT AWAY WITH IT" style "ach_title_got"
                    text "Attack Strade and be forgiven" style "ach_desc_got"
                else:
                    text "???" style "ach_title"
                    text "Attack Strade and be forgiven" style "ach_desc"
        hbox:
            if achievement.has("ach_ibuprofen_for_breakfast"):
                add "images/UI/achievement_copper_have.png"
            else:
                add "images/UI/achievement_copper_dont.png"
            vbox:
                if achievement.has("ach_ibuprofen_for_breakfast"):
                    text "IBUPROFEN FOR BREAKFAST" style "ach_title_got" size 28
                    text "Take more pills" style "ach_desc_got"
                else:
                    text "???" style "ach_title"
                    text "Take more pills" style "ach_desc"
        hbox:
            if achievement.has("ach_both"):
                add "images/UI/achievement_copper_have.png"
            else:
                add "images/UI/achievement_copper_dont.png"
            vbox:
                if achievement.has("ach_both"):
                    text "BOTH" style "ach_title_got"
                    text "Get Strade to use the hammer and drill" style "ach_desc_got" size 16
                else:
                    text "???" style "ach_title"
                    text "Get Strade to use the hammer and drill" style "ach_desc" size 16
        hbox:
            if achievement.has("ach_rens_little_oopsie"):
                add "images/UI/achievement_silver_have.png"
            else:
                add "images/UI/achievement_silver_dont.png"
            vbox:
                if achievement.has("ach_rens_little_oopsie"):
                    text "REN'S LITTLE OOPSIE" style "ach_title_got"
                    text "Die to Ren, accidentally" style "ach_desc_got"
                else:
                    text "???" style "ach_title"
                    text "Die to Ren, accidentally" style "ach_desc"
        hbox:
            if achievement.has("ach_collar"):
                add "images/UI/achievement_silver_have.png"
            else:
                add "images/UI/achievement_silver_dont.png"
            vbox:
                if achievement.has("ach_collar"):
                    text "COLLAR" style "ach_title_got"
                    text "Be offered the collar" style "ach_desc_got"
                else:
                    text "???" style "ach_title"
                    text "Be offered the collar" style "ach_desc"
        hbox:
            if achievement.has("ach_clean_hands"):
                add "images/UI/achievement_silver_have.png"
            else:
                add "images/UI/achievement_silver_dont.png"
            vbox:
                if achievement.has("ach_clean_hands"):
                    text "CLEAN HANDS" style "ach_title_got"
                    text "Survive with clean hands" style "ach_desc_got"
                else:
                    text "???" style "ach_title"
                    text "Survive with clean hands" style "ach_desc"
        hbox:
            if achievement.has("ach_bloody_hands"):
                add "images/UI/achievement_silver_have.png"
            else:
                add "images/UI/achievement_silver_dont.png"
            vbox:
                if achievement.has("ach_bloody_hands"):
                    text "BLOODY HANDS" style "ach_title_got"
                    text "Survive with bloody hands" style "ach_desc_got"
                else:
                    text "???" style "ach_title"
                    text "Survive with bloody hands" style "ach_desc"
        hbox:
            if achievement.has("ach_ren_watch"):
                add "images/UI/achievement_silver_have.png"
            else:
                add "images/UI/achievement_silver_dont.png"
            vbox:
                if achievement.has("ach_ren_watch"):
                    text "REN WATCH" style "ach_title_got"
                    text "Burn down while Ren watches" style "ach_desc_got"
                else:
                    text "???" style "ach_title"
                    text "Burn down while Ren watches" style "ach_desc"
        hbox:
            if achievement.has("ach_neck"):
                add "images/UI/achievement_silver_have.png"
            else:
                add "images/UI/achievement_silver_dont.png"
            vbox:
                if achievement.has("ach_neck"):
                    text "NECK" style "ach_title_got"
                    text "Stab Strade in the neck" style "ach_desc_got"
                else:
                    text "???" style "ach_title"
                    text "Stab Strade in the neck" style "ach_desc"
        hbox:
            if achievement.has("ach_tired_finger"):
                add "images/UI/achievement_silver_have.png"
            else:
                add "images/UI/achievement_silver_dont.png"
            vbox:
                if achievement.has("ach_tired_finger"):
                    text "TIRED FINGER" style "ach_title_got"
                    text "Keep the 'STRUGGLE!' bar up for a minute" style "ach_desc_got" size 15
                else:
                    text "???" style "ach_title"
                    text "Keep the 'STRUGGLE!' bar up for a minute" style "ach_desc" size 15
        hbox:
            if achievement.has("ach_rens_sacrifice"):
                add "images/UI/achievement_silver_have.png"
            else:
                add "images/UI/achievement_silver_dont.png"
            vbox:
                if achievement.has("ach_rens_sacrifice"):
                    text "REN'S SACRIFICE" style "ach_title_got"
                    text "Get Ren to set you free" style "ach_desc_got"
                else:
                    text "???" style "ach_title"
                    text "Get Ren to set you free" style "ach_desc"
        hbox:
            if achievement.has("ach_liar_liar"):
                add "images/UI/achievement_silver_have.png"
            else:
                add "images/UI/achievement_silver_dont.png"
            vbox:
                if achievement.has("ach_liar_liar"):
                    text "LIAR LIAR" style "ach_title_got"
                    text "Lie to Strade four times" style "ach_desc_got"
                else:
                    text "???" style "ach_title"
                    text "Lie to Strade four times" style "ach_desc"
        hbox:
            if achievement.has("ach_collector"):
                add "images/UI/achievement_gold_have.png"
            else:
                add "images/UI/achievement_gold_dont.png"
            vbox:
                if achievement.has("ach_collector"):
                    text "COLLECTOR" style "ach_title_got"
                    text "Get all 21 endings" style "ach_desc_got"
                else:
                    text "???" style "ach_title"
                    text "Get all 21 endings" style "ach_desc"
        hbox:
            if achievement.has("ach_professional"):
                add "images/UI/achievement_gold_have.png"
            else:
                add "images/UI/achievement_gold_dont.png"
            vbox:
                if achievement.has("ach_professional"):
                    text "PROFESSIONAL" style "ach_title_got"
                    text "Die 100 times" style "ach_desc_got"
                else:
                    text "???" style "ach_title"
                    text "Die 100 times" style "ach_desc"
        hbox:
            if achievement.has("ach_memelord"):
                add "images/UI/achievement_gold_have.png"
            else:
                add "images/UI/achievement_gold_dont.png"
            vbox:
                if achievement.has("ach_memelord"):
                    text "MEMELORD" style "ach_title_got"
                    text "Start a game with memelord mode on" style "ach_desc_got" size 16
                else:
                    text "???" style "ach_title"
                    text "Start a game with memelord mode on" style "ach_desc" size 16
        hbox:
            if achievement.has("ach_your_turn"):
                add "images/UI/achievement_gold_have.png"
            else:
                add "images/UI/achievement_gold_dont.png"
            vbox:
                if achievement.has("ach_your_turn"):
                    text "YOUR TURN" style "ach_title_got"
                    text "Torture Strade" style "ach_desc_got"
                else:
                    text "???" style "ach_title"
                    text "Torture Strade" style "ach_desc"
        hbox:
            if achievement.has("ach_this_is_romance"):
                add "images/UI/achievement_gold_have.png"
            else:
                add "images/UI/achievement_gold_dont.png"
            vbox:
                if achievement.has("ach_this_is_romance"):
                    text "THIS IS ROMANCE" style "ach_title_got"
                    text "Join Strade on the couch" style "ach_desc_got"
                else:
                    text "???" style "ach_title"
                    text "Join Strade on the couch" style "ach_desc"
        hbox:
            if achievement.has("ach_threes_a_crowd"):
                add "images/UI/achievement_gold_have.png"
            else:
                add "images/UI/achievement_gold_dont.png"
            vbox:
                if achievement.has("ach_threes_a_crowd"):
                    text "THREE'S A CROWD" style "ach_title_got"
                    text "Get Strade to 'join in'" style "ach_desc_got"
                else:
                    text "???" style "ach_title"
                    text "Get Strade to 'join in'" style "ach_desc"
        hbox:
            if achievement.has("ach_mercurial"):
                add "images/UI/achievement_black_mercurial_have.png"
            else:
                add "images/UI/achievement_black_dont.png"
            vbox:
                if achievement.has("ach_mercurial"):
                    text "MERCURIAL" style "ach_title_got"
                    text "Surprise Strade five times" style "ach_desc_got"
                else:
                    null height 10
                    text "???" style "ach_title"
        hbox:
            if achievement.has("ach_blue_dream"):
                add "images/UI/achievement_black_blue_have.png"
            else:
                add "images/UI/achievement_black_dont.png"
            vbox:
                if achievement.has("ach_blue_dream"):
                    text "BLUE DREAM" style "ach_title_got"
                    text "Dream of the river" style "ach_desc_got"
                else:
                    null height 10
                    text "???" style "ach_title"
        hbox:
            if achievement.has("ach_true_neutral"):
                add "images/UI/achievement_black_neutral_have.png"
            else:
                add "images/UI/achievement_black_dont.png"
            vbox:
                if achievement.has("ach_true_neutral"):
                    text "TRUE NEUTRAL" style "ach_title_got"
                    text "Achieve perfect balance" style "ach_desc_got"
                else:
                    null height 10
                    text "???" style "ach_title"

style ach_title:
    font "images/fonts/BravoRG.otf"
    color "#666666"
    size 30
style ach_desc:
    font "images/fonts/BravoRG.otf"
    color "#666666"
    size 18
style ach_title_got is ach_title:
    font "images/fonts/BravoRG.otf"
    color "#FFFFFF"
    size 30
style ach_desc_got is ach_desc:
    font "images/fonts/BravoRG.otf"
    color "#FFFFFF"
    size 18
style ach_label:
    xalign 0.5
style ach_label_text:
    font "images/fonts/BravoSC.otf"
style ach_vbox:
    xsize 190
style ach_hbox:
    spacing 10
screen warnings():
    tag menu


    use game_menu(_("Warnings"), scroll="viewport"):

        style_prefix "warnings"
        window style "warningsholder":
            has vbox
            spacing 5
            hbox:
                label "Warning" style "warninglabeltext"
                label "Severity" style "severitylabeltext"
            hbox:
                window style "warningtextholder":
                    text "Screen vibration, shaking, flashing " style "warningtext"
                window style "warningseverityholder_medium":
                    text "Medium: screen shakes are constant, one mild flash." style "severitytext"
            hbox:
                window style "warningtextholder":
                    text "Alcohol Consumption" style "warningtext"
                window style "warningseverityholder_mild":
                    text "Mild: visuals and text in beginning of story." style "severitytext"
            hbox:
                window style "warningtextholder":
                    text "Knife Violence" style "warningtext"
                window style "warningseverityholder_veryhigh":
                    text "Very High: images and text throughout story." style "severitytext"
            hbox:
                window style "warningtextholder":
                    text "Rape/Noncon\n " style "warningtext"
                window style "warningseverityholder_veryhigh":
                    text "Very High: images and text throughout story. *Turning off sexual content will lessen this to very mild." style "severitytext"
            hbox:
                window style "warningtextholder":
                    text "Assault with power tools" style "warningtext"
                window style "warningseverityholder_veryhigh":
                    text "Very High: images and text throughout story." style "severitytext"
            hbox:
                window style "warningtextholder":
                    text "Electrocution" style "warningtext"
                window style "warningseverityholder_medium":
                    text "Medium: text and screen vibration." style "severitytext"
            hbox:
                window style "warningtextholder":
                    text "Medical themes/Needles" style "warningtext"
                window style "warningseverityholder_medium":
                    text "Medium: text and images on screen." style "severitytext"
            hbox:
                window style "warningtextholder":
                    text "Mindbreak themes\n " style "warningtext"
                window style "warningseverityholder_high":
                    text "High: text descriptions- usually related to loss of sanity or repeated infatuation choices (Stockholm Syndrome)." style "severitytext"
            hbox:
                window style "warningtextholder":
                    text "Use/Misuse of pain medication" style "warningtext"
                window style "warningseverityholder_mild":
                    text "Mild: brief text description." style "severitytext"
            hbox:
                window style "warningtextholder":
                    text "Filming without consent" style "warningtext"
                window style "warningseverityholder_medium":
                    text "Medium: text and visuals in parts of the story." style "severitytext"
            hbox:
                window style "warningtextholder":
                    text "Self Harm/Suicide" style "warningtext"
                window style "warningseverityholder_high":
                    text "High: text and visuals mostly in the first parts of the story." style "severitytext"
            hbox:
                window style "warningtextholder":
                    text "Fire/Burning" style "warningtext"
                window style "warningseverityholder_high":
                    text "High: text and visuals in more than one part of the story." style "severitytext"
            hbox:
                window style "warningtextholder":
                    text "Body Mutilation" style "warningtext"
                window style "warningseverityholder_veryhigh":
                    text "Very High: eye gouging, gutting, severing fingers, severing tongue, and other mutilation of wounds." style "severitytext"
            hbox:
                window style "warningtextholder":
                    text "Falling Down Stairs" style "warningtext"
                window style "warningseverityholder_high":
                    text "High: more than once in the story, with accompanied visuals to be more immersive." style "severitytext"

style warninglabeltext is gui_label:
    xsize 400
    right_padding 20
style warninglabeltext_text is gui_label_text:
    xalign 1.0
style severitylabeltext is gui_label:
    xsize 700
    left_padding 20
style severitylabeltext_text is gui_label_text:
    xalign 0.0
style warningsholder:
    xsize 1100
    left_margin 100
    top_margin 20
style warningtextholder:
    xsize 400
    left_padding 10
    right_padding 10
    background Frame("images/UI/warning_bg.png")
style warningseverityholder:
    xsize 700
    left_padding 10
    right_padding 10
style warningseverityholder_veryhigh is warningseverityholder:
    background Frame("images/UI/warning_veryhigh_bg.png")
style warningseverityholder_high is warningseverityholder:
    background Frame("images/UI/warning_high_bg.png")
style warningseverityholder_medium is warningseverityholder:
    background Frame("images/UI/warning_medium_bg.png")
style warningseverityholder_mild is warningseverityholder:
    background Frame("images/UI/warning_mild_bg.png")
style warnings_label is gui_label
style warnings_label_text is gui_label_text
style warnings_text is gui_text
style warningtext is warnings_text:
    xalign 1.0
    size 24
style severitytext is warnings_text:
    xalign 0.0
    size 24




screen death(message):
    modal True
    zorder 202
    style_prefix "death"
    vbox at deathtitle:
        text "You Died" style "deathtitle"
        text message style "deathmessage"
    hbox at deathbuttons:
        spacing 100
        textbutton "LOAD" action [ShowMenu("load"), Stop("music")] style "deathbutton"
        textbutton "START OVER" action [MainMenu(confirm=False), Stop("music")] style "deathbutton"
        textbutton "CREDITS" action [ShowMenu("credits"), Stop("music")] style "deathbutton"
screen unalive(message):
    modal True
    zorder 202
    style_prefix "death"
    vbox at deathtitle:
        text "You Unalived" style "unalivetitle"
        text message style "unalivemessage"
    hbox at deathbuttons:
        spacing 100
        textbutton "LOAD" action [ShowMenu("load"), Stop("music")] style "unalivebutton"
        textbutton "START OVER" action [MainMenu(confirm=False), Stop("music")] style "unalivebutton"
        textbutton "CREDITS" action [ShowMenu("credits"), Stop("music")] style "unalivebutton"
screen survive(message):
    modal True
    zorder 202
    style_prefix "survive"
    vbox at deathtitle:
        if message == "You bit it clean off":
            text "You bit it clean off" style "survivetitle"
        else:
            text "You Lived" style "survivetitle"
        text message style "survivemessage"
    hbox at deathbuttons:
        spacing 100
        textbutton "LOAD" action [ShowMenu("load"), Stop("music")] style "survivebutton"
        textbutton "START OVER" action [MainMenu(confirm=False), Stop("music")] style "survivebutton"
        textbutton "CREDITS" action [ShowMenu("credits"), Stop("music")] style "survivebutton"
style deathtitle:
    size 200
    color "#33cc00"
    slow_cps 4
    font "images/fonts/spectrashell.otf"
    xalign 0.5
style survivetitle is deathtitle:
    color "#FFFFFF"
    slow_cps 6
style unalivetitle is deathtitle:
    color "#FFFFFF"
    outlines [ (absolute(7), "#c89efb", absolute(0), absolute(0)) ]
    slow_cps 6
style deathmessage:
    size 40
    color "#33cc00"
    font "images/fonts/BravoSC.otf"
    xalign 0.5
    yoffset -30
style survivemessage is deathmessage:
    color "#FFFFFF"
style unalivemessage is deathmessage:
    color "#FFFFFF"
    outlines [ (absolute(7), "#c89efb", absolute(0), absolute(0)) ]
style deathbutton:
    xalign 0.5
style deathbutton_text:
    size 50
    color "#666"
    hover_color "#33cc00"
    font "images/fonts/BravoSC.otf"
    xalign 0.5
style survivebutton:
    xalign 0.5
style survivebutton_text:
    size 50
    color "#33cc00"
    hover_color "#FFFFFF"
    font "images/fonts/BravoSC.otf"
    xalign 0.5
style unalivebutton:
    xalign 0.5
style unalivebutton_text:
    size 50
    color "#FFFFFF"
    hover_color "#c89efb"
    outlines [ (absolute(7), "#c89efb", absolute(0), absolute(0)) ]
    hover_outlines [ (absolute(7), "#ffffff", absolute(0), absolute(0)) ]
    font "images/fonts/BravoSC.otf"
    xalign 0.5
screen struggle(difficulty, struggleadd, message, win, lose):
    style_prefix "struggle"
    default timeholder = difficulty
    default timedistorter = 8
    if fighter > 4:
        $ timedistorter = 6
    if fighter < -4:
        $ timedistorter = 10
    $ strugglemultiplier = timeholder / difficulty
    $ struggleaddvariable = struggleadd * strugglemultiplier
    $ struggletimedistort = 0.05 + (strugglemultiplier / timedistorter)
    if persistent.timermenudiff == "Easy":
        $ struggletimedistort = 0.01 + (strugglemultiplier / timedistorter)
    $ timeholderhalf = timeholder/2
    modal True
    window at truecenter,struggletransform:
        has window at strugglebartransform
        style "strugglebarbg"
        label message
        if persistent.timermenudiff == "Hard":
            timer 0.00001 action SetLocalVariable('timeholder', timeholderhalf)
        timer 0.05 repeat True action [If(timeholder > 0, true=SetLocalVariable('timeholder', timeholder - struggletimedistort), false=[Hide(transition=Dissolve(0.25)), Jump(lose)]), If(timeholder > difficulty, true=[Hide(transition=Dissolve(0.25)), Jump(win)])]
        timer 60 action SetVariable('struggleminute', True)
        bar value timeholder range difficulty xmaximum 621 ymaximum 52 xalign 0.5 left_bar "images/UI/strugglebar_full.png" right_bar "images/UI/strugglebar_empty.png" thumb None bar_vertical False
    key "dismiss" action [SetLocalVariable('timeholder', timeholder + struggleaddvariable),Function(strugglesplash)]
style struggle_window:
    background None
    xsize 1102
    ysize 125
    top_padding 0
    xalign 0.5
style strugglebarbg:
    background "images/UI/strugglebar_bg.png"
    top_padding 33
    text_align 0.5
style struggle_label:
    yoffset -50
    xalign 0.5
style struggle_label_text:
    font "images/fonts/BravoSC.otf"
    outlines [ (absolute(7), "#000", absolute(0), absolute(0)) ]
    size 50
screen gameframe():
    zorder 100
    modal False
    add "gameframe"
screen countdown():
    timer 0.01 repeat True action If(time > 0, true=SetVariable('time', time - 0.01), false=[Hide('countdown'), Jump(timer_jump)])
    bar value time range timer_range xalign 0.5 yalign 0.366 xmaximum 500 ymaximum 43 left_bar Frame("timebar_empty.jpg", 10, 0) right_bar Frame("timebar_full.jpg", 10, 0) thumb None bar_vertical False
screen dialogue_nav():
    zorder 5
    textbutton "BACK" action Rollback() style "dialogue_button_back" at dialogue_button_back_transform
    textbutton "SKIP" action Skip() alternate Skip(fast=True, confirm=True) style "dialogue_button_skip" at dialogue_button_skip_transform
    textbutton "SAVE" action ShowMenu('save') alternate QuickSave(message='Quick save complete.', newest=True) style "dialogue_button_save" at dialogue_button_save_transform
    textbutton "LOAD" action ShowMenu('load') alternate QuickLoad(confirm=True) style "dialogue_button_load" at dialogue_button_load_transform
    textbutton "MENU" action ShowMenu('preferences') style "dialogue_button_menu" at dialogue_button_menu_transform
    textbutton "HIDE" action HideInterface() style "dialogue_button_hide" at dialogue_button_hide_transform
screen heartbeater():
    zorder 3
    add "effect_heartbeat"
    timer 0.3 repeat True action Hide('heartbeater')
screen heartbeater_red():
    zorder 3
    add "effect_heartbeat_red" at redjiggler
    timer 0.3 repeat True action Hide('heartbeater_red')
screen heartmeter():
    zorder 2
    hbox:
        ysize 85
        xsize 64
        ypos 525
        xpos 247
        if _last_say_who == "s" and renpy.get_screen("say") and not renpy.get_screen("choice") and renpy.count_displayables_in_layer('transient'):
            add "images/UI/heartmeter_bg.png":
                id "heartmeterheart"
            use heartmeter_heart
            if strade_love >= 100:
                hbox:
                    ysize 80
                    xsize 54
                    xpos -500
                    add "bleedingheart"
screen heartmeter_temporary():
    zorder 2
    hbox at heartmeter_temp_transform:
        ysize 50
        xsize 52
        ypos 545
        xpos 280
        add "images/UI/heartmeter_temp_bg.png":
            xoffset -27
            yoffset 3
        use heartmeter_heart
    timer 1.0 repeat True action Hide()
screen heartmeter_heart():
    $ strade_love_10 = strade_love - 10
    $ strade_love_20 = strade_love - 20
    $ strade_love_30 = strade_love - 30
    $ strade_love_40 = strade_love - 40
    $ strade_love_50 = strade_love - 50
    $ strade_love_60 = strade_love - 60
    $ strade_love_70 = strade_love - 70
    $ strade_love_80 = strade_love - 80
    $ strade_love_90 = strade_love - 90
    $ yposition = 8
    $ xposition = -74
    $ xwidthpos = 42
    $ xwidth = -42
    $ yheight = 40
    hbox:
        add "images/UI/heartmeter_0.png":
            ypos yposition
            xpos xposition
        bar value AnimatedValue(strade_love, range=10.0, delay=0.5):
            ypos yposition
            xpos xposition + xwidth
            xsize xwidthpos
            ysize yheight
            top_bar "images/UI/heartmeter_empty.png"
            bottom_bar "images/UI/heartmeter_1.png"
            bar_vertical True
        bar value AnimatedValue(strade_love_10, range=10.0, delay=0.5):
            ypos yposition
            xpos xposition + xwidth*2
            xsize xwidthpos
            ysize yheight
            top_bar "images/UI/heartmeter_empty.png"
            bottom_bar "images/UI/heartmeter_2.png"
            bar_vertical True
        bar value AnimatedValue(strade_love_20, range=10.0, delay=0.5):
            ypos yposition
            xpos xposition + xwidth*3
            xsize xwidthpos
            ysize yheight
            top_bar "images/UI/heartmeter_empty.png"
            bottom_bar "images/UI/heartmeter_3.png"
            bar_vertical True
        bar value AnimatedValue(strade_love_30, range=10.0, delay=0.5):
            ypos yposition
            xpos xposition + xwidth*4
            xsize xwidthpos
            ysize yheight
            top_bar "images/UI/heartmeter_empty.png"
            bottom_bar "images/UI/heartmeter_4.png"
            bar_vertical True
        bar value AnimatedValue(strade_love_40, range=10.0, delay=0.5):
            ypos yposition
            xpos xposition + xwidth*5
            xsize xwidthpos
            ysize yheight
            top_bar "images/UI/heartmeter_empty.png"
            bottom_bar "images/UI/heartmeter_5.png"
            bar_vertical True
        bar value AnimatedValue(strade_love_50, range=10.0, delay=0.5):
            ypos yposition
            xpos xposition + xwidth*6
            xsize xwidthpos
            ysize yheight
            top_bar "images/UI/heartmeter_empty.png"
            bottom_bar "images/UI/heartmeter_6.png"
            bar_vertical True
        bar value AnimatedValue(strade_love_60, range=10.0, delay=0.5):
            ypos yposition
            xpos xposition + xwidth*7
            xsize xwidthpos
            ysize yheight
            top_bar "images/UI/heartmeter_empty.png"
            bottom_bar "images/UI/heartmeter_7.png"
            bar_vertical True
        bar value AnimatedValue(strade_love_70, range=10.0, delay=0.5):
            ypos yposition
            xpos xposition + xwidth*8
            xsize xwidthpos
            ysize yheight
            top_bar "images/UI/heartmeter_empty.png"
            bottom_bar "images/UI/heartmeter_8.png"
            bar_vertical True
        bar value AnimatedValue(strade_love_80, range=10.0, delay=0.5):
            ypos yposition
            xpos xposition + xwidth*9
            xsize xwidthpos
            ysize yheight
            top_bar "images/UI/heartmeter_empty.png"
            bottom_bar "images/UI/heartmeter_9.png"
            bar_vertical True
screen bar_HP():
    style_prefix "bar"
    vbox at barjiggler:
        xsize 51
        ysize 523


        if greenbars:
            bar value AnimatedValue(health, range=100.0, delay=1.0,old_value=0):
                xsize 26
                ysize 432
                top_bar "images/UI/bar_HP_empty.png"
                bottom_bar "images/UI/bar_green_full.png"
                bottom_gutter 29
                if health < 100:
                    thumb "green_bar_thumb"
                thumb_offset 25
                bar_vertical True
        else:
            bar value AnimatedValue(health, range=100.0, delay=0.3):
                xsize 26
                ysize 432
                top_bar "images/UI/bar_HP_empty.png"
                bottom_bar "images/UI/bar_HP_full.png"
                bottom_gutter 29
                if health < 100:
                    thumb "HP_bar_thumb"
                thumb_offset 25
                bar_vertical True
        add "images/UI/bar_HP_shell.png":
            yoffset -482
            xoffset -13
        if health > 0:
            if greenbars:
                add "images/UI/bar_HP_greensymbol.png":
                    yoffset -552
                    xoffset 1
            else:
                add "images/UI/bar_HP_bloodsymbol.png":
                    yoffset -552
                    xoffset 1
        else:
            add "images/UI/bar_HP_deathsymbol.png":
                yoffset -552
                xoffset 1
screen bar_sanity():
    style_prefix "bar"
    vbox at barjiggler2:
        xsize 51
        ysize 523

        if greenbars:
            bar value AnimatedValue(health, range=100.0, delay=1.0,old_value=0):
                xsize 26
                ysize 432
                top_bar "images/UI/bar_HP_empty.png"
                bottom_bar "images/UI/bar_green_full.png"
                bottom_gutter 29
                if health < 100:
                    thumb "green_bar_thumb"
                thumb_offset 25
                bar_vertical True
        else:
            bar value AnimatedValue(sanity, range=100.0, delay=0.3):
                xsize 26
                ysize 432
                top_bar "images/UI/bar_HP_empty.png"
                bottom_bar "images/UI/bar_sanity_full.png"
                bottom_gutter 27
                if sanity < 100:
                    thumb "sanity_bar_thumb"
                thumb_offset 25
                bar_vertical True
        add "images/UI/bar_sanity_shell.png":
            yoffset -472
            xoffset -18
        if sanity > 0:
            if greenbars:
                add "images/UI/bar_sanity_greensymbol.png":
                    yoffset -538
                    xoffset 1
            else:
                add "images/UI/bar_sanity_sanitysymbol.png":
                    yoffset -538
                    xoffset 1
        else:
            add "images/UI/bar_HP_deathsymbol.png":
                yoffset -538
                xoffset 1
screen choosename():
    tag menu
    window at choosenametransform:
        style "nvl_window"
        has vbox
        xalign 0.5
        yalign 0.5
        label "{size=50}What's your name?{/size}" xalign 0.5 yalign 0.4
        null height 20
        input value VariableInputValue('player_name') exclude '{}[]()' length 20 xalign 0.5 yalign 0.5 color "#FFFFFF" size 50 font "images/fonts/BravoRG.otf"
        null height 20
        textbutton "NEXT >" action Return(value=_return) xalign 0.5
        key "K_RETURN" action Return(value=_return)

screen startgame():
    tag menu

    vbox:
        xalign 0.5
        yalign 0.5
        hbox:
            vbox:
                style_prefix "radio"
                label _("Sexual Content") xsize None xoffset 20
                textbutton _("Sexual Art (Dick Pics) and Text") action SetVariable("sexcontent", 1) xsize None
                textbutton _("Sexual Text Only") action SetVariable("sexcontent", 2) xsize None
                textbutton _("No Sexual Content") action SetVariable("sexcontent", 3) xsize None

            if persistent.memelordmode:
                vbox:
                    style_prefix "radio"
                    label _("Memelord Mode") xsize None xoffset 20
                    textbutton _("Off") action SetVariable("meme", False) xsize None
                    textbutton _("On") action SetVariable("meme", True) xsize None

        null height (4 * gui.pref_spacing)
        hbox:
            xalign 0.5
            yalign 0.5
            textbutton _("I'm Ready.") action [Return(value=_return),Hide("tutorial")]

    if not persistent.tutorialid2:
        timer 0.5 action Show('tutorial',message="This game contains {color=33cc00}optional sexual content{/color}:\nSexual content can be toggled mid-game in preferences.\nYou may have to rewind a bit for a scene to take on your new preference.\n{color=33cc00}Sexual content is not included in completion rewards or percentages{/color}.",xplacement=325,yplacement=10,tutorialid="tutorialid2")
        on "replaced" action Hide("tutorial")

screen tutorial(message, xplacement, yplacement, tutorialid):

    $ idholder = "persistent." + tutorialid


    modal False

    zorder 200

    style_prefix "tutorial"

    frame at tutorial_popup:
        xanchor 0.5
        yanchor 0.5
        xpos xplacement
        ypos yplacement

        has vbox
        xalign 0.5
        yalign 0.5

        label _(message):
            style "tutorial_prompt"
            xalign 0.5

        hbox:
            xalign 0.5
            spacing 100

            textbutton _("Got it") action [Hide(),SetVariable(idholder,True)]
            textbutton _("End Tutorial Mode") action [Hide(), Notify("Tutorial has been killed!"), Function(tutorial_off)]


style tutorial_frame is gui_frame
style tutorial_prompt is gui_prompt
style tutorial_prompt_text is gui_prompt_text
style tutorial_button is gui_medium_button
style tutorial_button_text is gui_medium_button_text

style tutorial_frame:
    background Frame("images/UI/tutorial_tip_bg.png", 20, 20)
    padding (30,30)
    xalign .5
    yalign .5

style tutorial_prompt_text:
    text_align 0.5
    layout "subtitle"

style tutorial_button:
    properties gui.button_properties("confirm_button")
    top_padding 10
    bottom_padding 0

style tutorial_button_text:
    properties gui.button_text_properties("confirm_button")
    size 25
style tutorial_prompt is confirm_prompt
style tutorial_prompt_text is confirm_prompt_text:
    size 25

style pref_label is gui_label
style pref_label_text is gui_label_text
style pref_vbox is vbox

style radio_label is pref_label
style radio_label_text is pref_label_text
style radio_button is gui_button
style radio_button_text is gui_button_text
style radio_vbox is pref_vbox

style check_label is pref_label
style check_label_text is pref_label_text
style check_button is gui_button
style check_button_text is gui_button_text
style check_vbox is pref_vbox

style sexcontent_label_text is pref_label_text
style sexcontent_label_text:
    size 30
style sexcontent_choice is radio_button
style sexcontent_choice_text:
    size 20
style preftooltip:
    color "#888"
    size 14
    xsize 250
style preftooltip:
    variant "small"
    size 20
style pref_tooltip2 is preftooltip:
    xpos 855
    ypos 250
style pref_tooltip2 is preftooltip:
    variant "small"
    xpos 1000
    ypos 250
style dialogue_button_text:
    font "images/fonts/SpringPeace.ttf"
    size 28
    color "#fff"
    hover_color "#33cc00"
    xalign 0.5
style dialogue_button_back:
    background "images/UI/dialoguemenu_back_idle.png"
    hover_background "images/UI/dialoguemenu_back_hover.png"
    xysize (146, 57)
style dialogue_button_skip:
    background "images/UI/dialoguemenu_skip_idle.png"
    hover_background "images/UI/dialoguemenu_skip_hover.png"
    xysize (116, 46)
style dialogue_button_save:
    background "images/UI/dialoguemenu_save_idle.png"
    hover_background "images/UI/dialoguemenu_save_hover.png"
    xysize (140, 49)
style dialogue_button_load:
    background "images/UI/dialoguemenu_load_idle.png"
    hover_background "images/UI/dialoguemenu_load_hover.png"
    xysize (138, 66)
style dialogue_button_menu:
    background "images/UI/dialoguemenu_menu_idle.png"
    hover_background "images/UI/dialoguemenu_menu_hover.png"
    xysize (131, 60)
style dialogue_button_hide:
    background "images/UI/dialoguemenu_hide_idle.png"
    hover_background "images/UI/dialoguemenu_hide_hover.png"
    xysize (112, 47)
style dialogue_button_back_text is dialogue_button_text:
    xoffset 17
    yoffset 3
style dialogue_button_skip_text is dialogue_button_text:
    size 24
    xoffset -11
    yoffset 2
style dialogue_button_save_text is dialogue_button_text:
    size 24
    xoffset -8
    yoffset 4
style dialogue_button_load_text is dialogue_button_text:
    xoffset 12
    yoffset 4
style dialogue_button_menu_text is dialogue_button_text:
    xoffset 25
    yoffset 3
style dialogue_button_hide_text is dialogue_button_text:
    size 24
    xoffset -22
    yoffset -1

screen renscare_button():
    imagebutton idle "renscare_empty" hovered [Hide(screen="renscare_button"), Hide(screen="spider_button"), Hide(screen="basement_rest"), Hide(screen="basement_struggle"), Hide(screen="basement_struggle_anim"), Jump("night1_renscare")] action NullAction() style "renscare_button"
style renscare_button:
    xoffset 0
    yoffset 0

screen spider_button():
    imagebutton idle "spider_empty" hovered [Hide(screen="spider_button"), Hide(screen="renscare_button"), Hide(screen="basement_rest"), Hide(screen="basement_struggle"), Hide(screen="basement_struggle_anim"), Jump("night1_spiderscare")] action NullAction() style "spider_button"
style spider_button:
    xoffset 760
    yoffset 560

screen basement_rest(night):
    modal False
    default night = 1
    if night == 1:
        $ boundjump = "night1_rest"
        $ unboundjump = "night1_search_rest"
    if night == 2:
        $ boundjump = "night2_rest"
        $ unboundjump = "night2_search_rest"
    if night == 3:
        $ boundjump = "night3_rest"
        $ unboundjump = "night3_rest"
    fixed at restbutton_transform:
        xsize 500
        ysize 66
        yalign 1.0
        xalign 0.5
        add "images/UI/button_rest.png"
        if bound:
            textbutton "Rest" ysize 150 action [Hide(screen="renscare_button"), Hide(screen="spider_button"), Hide(screen="basement_rest"), Hide(screen="basement_struggle"), Hide(screen="basement_struggle_anim"), Hide(screen="basement_search"), Show(screen="bar_HP"), Show(screen="bar_sanity"), Jump(boundjump)] style "restbutton"
        else:
            textbutton "Rest" ysize 150 action [Hide(screen="basement_rest"), Hide(screen="basement_struggle"), Hide(screen="basement_struggle_anim"), Hide(screen="basement_search"), Hide(screen="knifeattack"), Show(screen="bar_HP"), Show(screen="bar_sanity"), Jump(unboundjump)] style "restbutton"
style restbutton:
    xalign 0.5
    top_padding 5
    right_padding 60
    left_padding 60
style restbutton_text:
    text_align 0.5
    color "#fff"
    hover_color "#33cc00"
    size 35
    font "images/fonts/SpringPeace.ttf"

screen basement_struggle(struggleattempt, night):
    modal False
    default struggleattempt = 0
    default night = 1
    fixed at strugglebutton_transform:
        xsize 227
        ysize 157
        yalign 0.0
        xalign 0.5
        add "images/UI/button_struggle.png"
        if night == 1:
            if struggleattempt < 3:
                $ struggleattempt += 1
                imagebutton idle "images/UI/button_bound_1.png" hover "images/UI/button_bound_hover.png" action [Play('sound', "audio/sfx_tape_pull.ogg", selected=None), Show(screen="basement_struggle_anim", struggleattempt=struggleattempt, night=night)] style "strugglebutton"
            else:
                imagebutton idle "images/UI/button_bound_1.png" hover "images/UI/button_bound_hover.png" action [Play('sound', "audio/sfx_tape_free.ogg", selected=None), Hide(screen="renscare_button"), Hide(screen="spider_button"), Hide(screen="basement_rest"), Hide(screen="basement_struggle"), Jump("night1_unbound")] style "strugglebutton"
        if night == 2:
            if struggleattempt < 5:
                $ struggleattempt += 1
                imagebutton idle "images/UI/button_bound_1.png" hover "images/UI/button_bound_hover.png" action [Play('sound', "audio/sfx_tape_pull.ogg", selected=None), Show(screen="basement_struggle_anim", struggleattempt=struggleattempt, night=night)] style "strugglebutton"
            else:
                imagebutton idle "images/UI/button_bound_1.png" hover "images/UI/button_bound_hover.png" action [Play('sound', "audio/sfx_tape_pull.ogg", selected=None), Hide(screen="basement_rest"), Hide(screen="basement_struggle"), Jump("night2_strugglegiveup")] style "strugglebutton"
        if night == 3:
            imagebutton idle "images/UI/button_bandage_bound_1.png" hover "images/UI/button_bandage_bound_hover.png" action [Play('sound', "audio/sfx_tape_pull.ogg", selected=None), Show(screen="basement_struggle_anim", struggleattempt=struggleattempt, night=night)] style "strugglebutton"
screen basement_struggle_anim(struggleattempt, night):
    modal False
    default struggleattempt = 0
    default night = 1
    fixed at strugglebutton_anim_transform:
        xsize 227
        ysize 157
        yalign 0.0
        xalign 0.5
        add "images/UI/button_struggle.png"
        if night == 3:
            add "strugglebutton_bandage_anim":
                xoffset 63
        else:
            add "strugglebutton_anim":
                xoffset 63
    if night == 3:
        timer 0.5 action [Hide(),Hide(screen="basement_rest"), Hide(screen="basement_search"), Hide(screen="basement_struggle"), Jump("night3_strugglegiveup")]
    else:
        timer 0.5 action [Hide(),Show(screen="basement_struggle", struggleattempt=struggleattempt, night=night)]
style strugglebutton:
    xalign 0.55
screen basement_search(night):
    modal False
    layer "farback"
    default night = 1
    if night == 1:
        $ stairsjump = "night1_search_leave"
        $ foodjump = "night1_search_food"
        $ cabinet1jump = "night1_search_cabinet_1"
        $ cabinet2jump = "night1_search_cabinet_2"
        $ cabinet3jump = "night1_search_cabinet_3"
        $ weaponjump = "night1_search_cabinet_4"
    if night == 2:
        $ stairsjump = "night2_search_leave"
        $ foodjump = "night2_search_food"
        $ cabinet1jump = "night2_search_cabinet_1"
        $ cabinet2jump = "night2_search_cabinet_2"
        $ cabinet3jump = "night2_search_cabinet_3"
        $ weaponjump = "night2_search_cabinet_4"
        $ doorjump = "night2_search_door"
        $ gratejump = "night2_search_grate"
    if night == 3:
        $ gratejump = "night3_search_grate"
    if night == 33:
        $ stairsjump = "night3_search_leave"
        $ doorjump = "night3_search_door"
    if nightsearch_stairs and night != 3:
        imagebutton focus_mask True idle "images/UI/button_search_stairs.png" hover "images/UI/button_search_stairs_hover.png" action [Hide(), Hide(screen="basement_rest"), Hide(screen="knifeattack"), Show(screen="bar_HP"), Show(screen="bar_sanity"), Jump(stairsjump)] mouse "hand":
            yoffset -465
            xoffset -1280
    if nightsearch_food and (night == 1 or night == 2):
        imagebutton idle "images/UI/button_search_fridge.png" hover "images/UI/button_search_fridge_hover.png" action [Hide(), Hide(screen="basement_rest"), Hide(screen="knifeattack"), Show(screen="bar_HP"), Show(screen="bar_sanity"), Jump(foodjump)] mouse "hand":
            yoffset 601
            xoffset 1375
    if nightsearch_cabinet_1 and (night == 1 or night == 2):
        imagebutton idle "images/UI/button_search_cabinet1.png" hover "images/UI/button_search_cabinet1_hover.png" action [Hide(), Hide(screen="basement_rest"), Hide(screen="knifeattack"), Show(screen="bar_HP"), Show(screen="bar_sanity"), Jump(cabinet1jump)] mouse "hand":
            yoffset 537
            xoffset 414
    if nightsearch_cabinet_2 and (night == 1 or night == 2):
        imagebutton idle "images/UI/button_search_cabinet2.png" hover "images/UI/button_search_cabinet2_hover.png" action [Hide(), Hide(screen="basement_rest"), Hide(screen="knifeattack"), Show(screen="bar_HP"), Show(screen="bar_sanity"), Jump(cabinet2jump)] mouse "hand":
            yoffset 47
            xoffset -34
    if nightsearch_cabinet_3 and (night == 1 or night == 2):
        imagebutton idle "images/UI/button_search_drawer1.png" hover "images/UI/button_search_drawer1_hover.png" action [Hide(), Hide(screen="basement_rest"), Hide(screen="knifeattack"), Show(screen="bar_HP"), Show(screen="bar_sanity"), Jump(cabinet3jump)] mouse "hand":
            yoffset 475
            xoffset 644
    if nightsearch_weapon and (night == 1 or night == 2):
        imagebutton idle "images/UI/button_search_drawer2.png" hover "images/UI/button_search_drawer2_hover.png" action [Hide(), Hide(screen="basement_rest"), Hide(screen="knifeattack"), Show(screen="bar_HP"), Show(screen="bar_sanity"), Jump(weaponjump)] mouse "hand":
            yoffset 472
            xoffset 854
    if nightsearch_door and night == 2:
        imagebutton focus_mask True idle "images/UI/button_search_door.png" hover "images/UI/button_search_door_hover.png" action [Hide(), Hide(screen="basement_rest"), Hide(screen="knifeattack"), Show(screen="bar_HP"), Show(screen="bar_sanity"), Jump(doorjump)] mouse "hand":
            yoffset -177
            xoffset 1968
    if nightsearch_door and night == 33:
        imagebutton focus_mask True idle "images/UI/button_search_door.png" hover "images/UI/button_search_door_hoverclosed.png" action [Hide(), Hide(screen="basement_rest"), Hide(screen="knifeattack"), Show(screen="bar_HP"), Show(screen="bar_sanity"), Jump(doorjump)] mouse "hand":
            yoffset -177
            xoffset 1968
    if nightsearch_grate and (night == 2 or night == 3) and rengrate:
        imagebutton focus_mask True idle "images/UI/button_search_grate.png" hover "images/UI/button_search_grate_hover.png" action [Hide(), Hide(screen="basement_rest"), Hide(screen="knifeattack"), Show(screen="bar_HP"), Show(screen="bar_sanity"), Jump(gratejump)] mouse "hand":
            yoffset 1072
            xoffset 475
screen knifeattack(result, placement):
    modal False
    default placement = "side"
    default result = "ambush"
    if knife:
        if placement == "side":
            fixed at knifeattackbutton_transform_side:
                xsize 157
                ysize 227
                yalign 0.45
                xalign 1.0
                add "button_struggle_right"
                if result == "ambush":
                    imagebutton idle "images/UI/button_knife.png" hover "images/UI/button_knife_hover.png" action [Hide(), Hide(screen="basement_rest"), Hide(screen="basement_search"), Show(screen="bar_HP"), Show(screen="bar_sanity"), Jump("night1_search_ambush")] style "knifebutton_side"
                if result == "failure":
                    imagebutton idle "images/UI/button_knife.png" hover "images/UI/button_knife_hover.png" action [Hide(), Jump("knifeattackfailure")] style "knifebutton_side"
                if result == "success":
                    imagebutton idle "images/UI/button_knife.png" hover "images/UI/button_knife_hover.png" action [Hide(), Jump("knifeattacksuccess")] style "knifebutton_side"
                if result == "ren":
                    imagebutton idle "images/UI/button_knife.png" hover "images/UI/button_knife_hover.png" action [Hide(), Jump("knifeattackren")] style "knifebutton_side"
                if result == "noncon":
                    imagebutton idle "images/UI/button_knife.png" hover "images/UI/button_knife_hover.png" action [Hide(), Jump("knifeattacknoncon")] style "knifebutton_side"
        if placement == "top":
            fixed at knifeattackbutton_transform:
                xsize 227
                ysize 157
                yalign 0.0
                xalign 0.5
                add "images/UI/button_struggle.png"
                if result == "ambush":
                    imagebutton idle "images/UI/button_knife.png" hover "images/UI/button_knife_hover.png" action [Hide(), Hide(screen="basement_rest"), Hide(screen="basement_search"), Show(screen="bar_HP"), Show(screen="bar_sanity"), Jump("night1_search_ambush")] style "knifebutton"
                if result == "failure":
                    imagebutton idle "images/UI/button_knife.png" hover "images/UI/button_knife_hover.png" action [Hide(), Jump("knifeattackfailure")] style "knifebutton"
                if result == "success":
                    imagebutton idle "images/UI/button_knife.png" hover "images/UI/button_knife_hover.png" action [Hide(), Jump("knifeattacksuccess")] style "knifebutton"
                if result == "ren":
                    imagebutton idle "images/UI/button_knife.png" hover "images/UI/button_knife_hover.png" action [Hide(), Jump("knifeattackren")] style "knifebutton"
                if result == "noncon":
                    imagebutton idle "images/UI/button_knife.png" hover "images/UI/button_knife_hover.png" action [Hide(), Jump("knifeattacknoncon")] style "knifebutton"
style knifebutton:
    top_margin 10
    xalign 0.55
style knifebutton_side:
    top_margin 150
    xoffset 20
    yalign 0.5
screen hammerdrill():
    modal False
    imagebutton idle "images/UI/hammerdrill_empty.png" hovered SetVariable("hammerdrillside", 1) action [Hide(), SetVariable("hammerdrillexp", 1), Show(screen="bar_HP"), Show(screen="bar_sanity"), Jump("day2_drill")] mouse "hand" style "drillbutton"
    imagebutton idle "images/UI/hammerdrill_empty.png" hovered SetVariable("hammerdrillside", 2) action [Hide(), SetVariable("hammerdrillexp", 1), Show(screen="bar_HP"), Show(screen="bar_sanity"), Jump("day2_hammer")] mouse "hand" style "hammerbutton"
    timer 8 action SetVariable("hammerdrillexp", 2)
    timer 13 action SetVariable("hammerdrillexp", 3)
    timer 18.0 action [Hide(), Show(screen="bar_HP"), Show(screen="bar_sanity"), Jump("day2_both")]
style drillbutton:
    xalign 0
    xoffset -200
style hammerbutton:
    xalign 1.0
    xoffset 200
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc

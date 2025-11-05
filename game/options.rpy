













define config.name = _("YKMET Strade")
define config.steam_appid = 3515380





define gui.show_name = True




define config.version = "1.0.2"





define gui.about = _p("""
""")






define build.name = "YKMETStrade"



define config.side_image_only_not_showing = True
define config.screenshot_pattern = config.basedir + "/game/images/screenshots/screenshot%04d.png"







define config.has_sound = True
define config.has_music = True
define config.has_voice = False





define config.sample_sound = "audio/sfx_bone_snap2.ogg"







define config.main_menu_music = "audio/music_mainmenu.ogg"










define config.enter_transition = PushMove(0.2, "pushup")
define config.exit_transition = PushMove(0.2, "pushdown")




define config.intra_transition = None





define config.after_load_transition = ImageDissolve("images/UI/transition_chainwipe.png", 1.0, ramplen=2)




define config.end_game_transition = None
















define config.window = "auto"




define config.window_show_transition = Dissolve(.2)
define config.window_hide_transition = Dissolve(.2)







default preferences.text_cps = 0





default preferences.afm_time = 15
















define config.save_directory = "YKMETStrade-1683122269"






define config.window_icon = "gui/window_icon.png"





init python:




















    build.classify('**~', None)
    build.classify('**.bak', None)
    build.classify('**/.**', None)
    build.classify('**/#**', None)
    build.classify('**/thumbs.db', None)
    build.classify('game/**.rpy', None)
    build.classify('game/**.png', 'archive')
    build.classify('game/**.jpg', 'archive')









    build.documentation('*.html')
    build.documentation('*.txt')


    renpy.music.register_channel('ambient','sfx',loop=True,)
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc

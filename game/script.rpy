init:
    python:
        import random
        import math
        class Shaker(object):
            anchors = {
                'top' : 0.0,
                'center' : 0.5,
                'bottom' : 1.0,
                'left' : 0.0,
                'right' : 1.0,
                }
            def __init__(self, start, child, dist):
                if start is None:
                    start = child.get_placement()
                
                self.start = [ self.anchors.get(i, i) for i in start ]  
                self.dist = dist    
                self.child = child
            
            def __call__(self, t, sizes):
                
                
                def fti(x, r):
                    if x is None:
                        x = 0
                    if isinstance(x, float):
                        return int(x * r)
                    else:
                        return x
                xpos, ypos, xanchor, yanchor = [ fti(a, b) for a, b in zip(self.start, sizes) ]
                xpos = xpos - xanchor
                ypos = ypos - yanchor
                nx = xpos + (1.0-t) * self.dist * (renpy.random.random()*2-1)
                ny = ypos + (1.0-t) * self.dist * (renpy.random.random()*2-1)
                return (int(nx), int(ny), 0, 0)
        def _Shake(start, time, child=None, dist=100.0, **properties):
            move = Shaker(start, child, dist=dist)
            return renpy.display.layout.Motion(move,
                          time,
                          child,
                          add_sizes=True,
                          **properties)
        Shake = renpy.curry(_Shake)
init 800 python:
    class MouseParallax(renpy.Displayable):
        def __init__(self,layer_info):
            super(renpy.Displayable,self).__init__()
            self.xoffset,self.yoffset=0.0,0.0
            self.sort_layer=sorted(layer_info,reverse=True)
            cflayer=[]
            masteryet=False
            for m,n in self.sort_layer:
                if(not masteryet)and(m<41):
                    cflayer.append("master")
                    masteryet=True
                cflayer.append(n)
            if not masteryet:
                cflayer.append("master")
            cflayer.extend(["transient","screens","overlay"])
            config.layers=cflayer
            config.overlay_functions.append(self.overlay)
            return
        def render(self,width,height,st,at):
            return renpy.Render(width,height)
        def parallax(self,m):
            func = renpy.curry(trans)(disp=self, m=m)
            return Transform(function=func)
        def overlay(self):
            ui.add(self)
            for m,n in self.sort_layer:
                renpy.layer_at_list([self.parallax(m)],n)
            return
        def event(self,ev,x,y,st):
            import pygame
            if ev.type==pygame.MOUSEMOTION:
                self.xoffset,self.yoffset=((float)(x)/(config.screen_width))-0.5,((float)(y)/(config.screen_height))-0.5
            return
    MouseParallax([(-1400,"farback"),(40,"back"),(-20,"front"),(-200,"inyourface")])

    def trans(d, st, at, disp=None, m=None):
        d.xoffset, d.yoffset = int(round(m*disp.xoffset*1.8)), int(round(m*disp.yoffset))
        return 0
init:
    $ smallshake = Shake((0, 0, 0, 0), 100.0, dist=2)
    $ largeshake = Shake((0, 0, 0, 0), 100.0, dist=4)
    $ vpunchhard = Move((0, 25), (0, -25), .10, bounce=True, repeat=True, delay=.275)
    $ hpunchhard = Move((25, 0), (-25, 0), .10, bounce=True, repeat=True, delay=.275)
    $ vpunchtiny = Move((0, 5), (0, -5), .2, repeat=True, delay=.3)
    $ hpunchtiny = Move((5, 0), (-5, 0), .2, repeat=True, delay=.3)
    $ quickdissolve = Dissolve(0.25)

    define config.mouse = {}
    define config.mouse['hand'] = [ ( "gui/handarrow.png", 0, 0) ]
    define config.mouse['pressed_hand'] = [ ( "gui/handarrow_pressed.png", 0, 0) ]
init python:
    def check_stats():
        try:
            if store.stat_health != 0:
                if store.stat_health < 0:
                    renpy.show("effect_injury", layer="screens")
                    renpy.run(Show("bar_HP"))
                    if store.health > 0:
                        renpy.show("effect_injury_2", layer="screens", zorder=-1)
                store.health = store.health + store.stat_health
                store.stat_health = 0
                if store.health > 100:
                    store.health = 100
                if store.health < 0:
                    store.health = 0
            if store.stat_sanity != 0:
                if store.stat_sanity < 0:
                    renpy.show("effect_sanityhit", layer="screens")
                    renpy.run(Show("bar_sanity"))
                    if store.sanity > 0:
                        renpy.show("effect_sanityhit_2", layer="screens", zorder=-1)
                store.sanity = store.sanity + store.stat_sanity
                store.stat_sanity = 0
                if store.sanity > 100:
                    store.sanity = 100
                if store.sanity < 0:
                    store.sanity = 0
            if store.stat_love != 0:
                if store.stat_love > 0:
                    if renpy.get_displayable("heartmeter", "heartmeterheart"):
                        if (store.strade_love + store.stat_love) < 90:
                            renpy.run(Show("heartbeater"))
                        else:
                            renpy.run(Show("heartbeater_red"))
                    else:
                        if (store.strade_love + store.stat_love) < 90:
                            renpy.run(Show("heartmeter_temporary"))
                            renpy.run(Show("heartbeater"))
                        else:
                            renpy.run(Show("heartmeter_temporary"))
                            renpy.run(Show("heartbeater_red"))
                store.strade_love = store.strade_love + store.stat_love
                store.stat_love = 0
                if store.strade_love > 100:
                    store.strade_love = 100
                if store.strade_love < 0:
                    store.strade_love = 0
            if store.sexcontent == 1:
                store.sex = True
                store.sexcg = True
            elif store.sexcontent == 2:
                store.sex = True
                store.sexcg = False
            else:
                store.sex = False
                store.sexcg = False
        except:
            pass
    config.python_callbacks.append(check_stats)

    def on_screenshot(filename):
        if len(persistent.screenshots) < 100:
            renpy.call_in_new_context("screenshot_ach_checker")
            renpy.notify("Screenshot taken and added to Photo Gallery!")
            renpy.take_screenshot((200,116))
            photo = renpy.game.interface.get_screenshot()
            photoid = filename[-8:-4]
            photodir = config.basedir + "/game/images/screenshots/screenshot" + photoid + "_thumb.png"
            f = open(photodir,"wb")
            f.write(photo)
            f.close()
            persistent.screenshots.append(filename)
            renpy.save_persistent()
            if meme and cameratime:
                renpy.call_in_new_context("screenshotmeme")
        else:
            renpy.run(Show('okmessage',message="Your Photo Gallery is full!\n\nIf you want to take more screenshots,\nvisit your Photo Gallery in the 'Unlockables' section\nand delete a few screenshots to free up space."))
            os.remove(filename)

    config.screenshot_callback = on_screenshot

    def nouiscreenshot():
        if len(persistent.screenshots) < 100:
            renpy.call_in_new_context("autoscreenshot")
            renpy.notify("Screenshot taken and added to Photo Gallery!")
            renpy.save_persistent()
        else:
            renpy.run(Show('okmessage',message="Your Photo Gallery is full!\n\nIf you want to take more screenshots,\nvisit your Photo Gallery in the 'Unlockables' section\nand delete a few screenshots to free up space."))

    def savepersistent():
        renpy.save_persistent()

    def conceptartgive():
        nothave = []
        for element in conceptart:
            if element not in persistent.conceptarthave:
                nothave.append(element)
        import random
        newconceptart = random.choice(nothave)
        persistent.conceptarthave.append(newconceptart)
        renpy.save_persistent()

    def conceptarttake():
        persistent.conceptarthave = list()
        renpy.save_persistent()

    if persistent.tutorialid1 is None:
        persistent.tutorialid1 = False
    if persistent.tutorialid2 is None:
        persistent.tutorialid2 = False
    if persistent.tutorialid3 is None:
        persistent.tutorialid3 = False
    if persistent.tutorialid4 is None:
        persistent.tutorialid4 = False
    if persistent.tutorialid5 is None:
        persistent.tutorialid5 = False
    if persistent.timermenus is None:
        persistent.timermenus = True
    if persistent.timermenudiff is None:
        persistent.timermenudiff = "Normal"
    if persistent.saychainmotion is None:
        persistent.saychainmotion = True
    if persistent.endings is None:
        persistent.endings = set()
    if persistent.bgs is None:
        persistent.bgs = set()
    if persistent.cgs is None:
        persistent.cgs = set()
    if persistent.sex_cgs is None:
        persistent.sex_cgs = set()
    if persistent.deathcounter is None:
        persistent.deathcounter = 0
    if persistent.deathtokens is None:
        persistent.deathtokens = 0
    if persistent.deathnames is None:
        persistent.deathnames = [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]
    if persistent.deathhints is None:
        persistent.deathhints = [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]
    if persistent.deathwalkthroughs is None:
        persistent.deathwalkthroughs = [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]
    if persistent.screenshots is None:
        persistent.screenshots = list()
    if persistent.conceptunlock is None:
        persistent.conceptunlock = False
    if persistent.biostradeunlock is None:
        persistent.biostradeunlock = False
    if persistent.biorenunlock is None:
        persistent.biorenunlock = False
    if persistent.rendiscovered is None:
        persistent.rendiscovered = False
    if persistent.memelordmode is None:
        persistent.memelordmode = False
    if persistent.conceptarthave is None:
        persistent.conceptarthave = list()
    persistent.achievementnumber = (sum([achievement.has("ach_collector"),achievement.has("ach_true_neutral"),achievement.has("ach_rens_little_oopsie"),achievement.has("ach_dead_club"),achievement.has("ach_blue_dream"),achievement.has("ach_collar"),achievement.has("ach_clean_hands"),achievement.has("ach_bloody_hands"),achievement.has("ach_nice"),achievement.has("ach_professional"),achievement.has("ach_ren_watch"),achievement.has("ach_soda"),achievement.has("ach_neck"),achievement.has("ach_tired_finger"),achievement.has("ach_sorry"),achievement.has("ach_uno_reverse"),achievement.has("ach_photographer"),achievement.has("ach_memelord"),achievement.has("ach_your_turn"),achievement.has("ach_dick_move"),achievement.has("ach_got_away_with_it"),achievement.has("ach_this_is_romance"),achievement.has("ach_ibuprofen_for_breakfast"),achievement.has("ach_both"),achievement.has("ach_threes_a_crowd"),achievement.has("ach_rens_sacrifice"),achievement.has("ach_liar_liar"),achievement.has("ach_mercurial")]))

    def tutorial_on():
        persistent.tutorialid1 = False
        persistent.tutorialid2 = False
        persistent.tutorialid3 = False
        persistent.tutorialid4 = False
        persistent.tutorialid5 = False
    def tutorial_off():
        persistent.tutorialid1 = True
        persistent.tutorialid2 = True
        persistent.tutorialid3 = True
        persistent.tutorialid4 = True
        persistent.tutorialid5 = True
    def choicehistory(what):
        what = what.replace("[player_name]", player_name)
        narrator.add_history(kind="adv", who="choice", what=what)
    def customfiledelete(x):
        renpy.unlink_save(x)
    def PhotoDelete(photo):
        persistent.screenshots.remove(photo)
        photothumb = photo[:-4] + "_thumb.png"
        photopath = photo[-37:]
        if renpy.loadable(photopath):
            import os
            os.remove(photo)
            os.remove(photothumb)
        renpy.free_memory()
    def destroy_all_photos():
        for photo in persistent.screenshots[:]:
            persistent.screenshots.remove(photo)
            photothumb = photo[:-4] + "_thumb.png"
            photopath = photo[-37:]
            if renpy.loadable(photopath):
                import os
                os.remove(photo)
                os.remove(photothumb)
            renpy.free_memory()
        persistent.screenshots = list()
    def destroy_progress():
        for attr in dir(persistent):
            if not callable(attr) and not attr.startswith("_"):
                setattr(persistent, attr, None)
        for slot in renpy.list_saved_games(fast=True):
            renpy.unlink_save(slot)
        persistent._clear(progress=True)
        persistent.deathcounter = 0
        persistent.deathtokens = 0
        persistent.endings = set()
        persistent.bgs = set()
        persistent.cgs = set()
        persistent.sex_cgs = set()
        persistent.screenshots = list()
        persistent.conceptarthave = list()
        persistent.deathnames = [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]
        persistent.deathhints = [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]
        persistent.deathwalkthroughs = [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]
        persistent.rendiscovered = False
        persistent.conceptunlock = False
        persistent.biostradeunlock = False
        persistent.biorenunlock = False
        persistent.memelordmode = False
        achievement.clear_all()
        renpy.notify("All data and saves cleared.")
        return
    def strugglesplash():
        renpy.show("effect_strugglesplash")


define p = DynamicCharacter("player_name",color="FFF", namebox_background="images/UI/who_base_mc.png")
define s = DynamicCharacter("strade_name",color="FFF",image="strade",window_background="images/UI/dialogue_base_strade.png")
define r = DynamicCharacter("ren_name",color="FFF",image="ren")
define dream = DynamicCharacter("dream_name",color="FFF",window_background="images/UI/dialogue_base_strade.png", what_color="#33cc00")
define narrator = Character (None, what_color="BBB")


define audio.mainmenu = "audio/music_mainmenu.ogg"
define audio.submenu = "audio/music_menu.ogg"
define audio.barmusic = "audio/music_barmusic.ogg"
define audio.basementmusic = "audio/music_basement_night.ogg"
define audio.credits = "audio/music_credits.ogg"
define audio.death = "audio/music_death.ogg"
define audio.dream1 = "audio/music_dream.ogg"
define audio.dream2 = "audio/music_dream_2.ogg"
define audio.ren = "audio/music_ren.ogg"
define audio.renattack = "audio/music_ren_attack.ogg"
define audio.reversal1 = "audio/music_reversal_1.ogg"
define audio.reversal2 = "audio/music_reversal_2.ogg"
define audio.reversal3 = "audio/music_reversal_3.ogg"
define audio.saw = "audio/music_saw.ogg"
define audio.struggle = "audio/music_struggle.ogg"
define audio.survivalclean = "audio/music_survival_clean.ogg"
define audio.survivalchained = "audio/music_survival_chained.ogg"
define audio.survivalbloody = "audio/music_survival_bloody.ogg"
define audio.suspense = "audio/music_suspense_alone.ogg"
define audio.suspensenight = "audio/music_suspense_night.ogg"
define audio.suspensestrade = "audio/music_suspense_strade.ogg"
define audio.torture1 = "audio/music_torture_1.ogg"
define audio.torture2 = "audio/music_torture_2.ogg"
define audio.torture3 = "audio/music_torture_3.ogg"
define audio.torturenight1 = "audio/music_torture_night_1.ogg"
define audio.torturenight2 = "audio/music_torture_night_2.ogg"
define audio.torturenight3 = "audio/music_torture_night_3.ogg"
define audio.torturecombo = "audio/music_torture_combo.ogg"
define audio.shittyloop = "audio/music_shittyloop.ogg"

define audio.rain = "audio/ambient_rain.ogg"
define audio.basement = "audio/ambient_basement.ogg"
define audio.battery = "audio/ambient_battery.ogg"
define audio.outside = "audio/ambient_outside.ogg"



image strade = im.Composite(
    (794, 720),
    (0, 0), "images/sprites/standing/bases/standing.png",
    (270, 0), "images/sprites/standing/heads/neutral.png")
image strade neutral = im.Composite(
    (794, 720),
    (0, 0), "images/sprites/standing/bases/standing.png",
    (270, 0), "images/sprites/standing/heads/neutral.png")
image strade question = im.Composite(
    (794, 720),
    (0, 0), "images/sprites/standing/bases/standing.png",
    (270, 0), "images/sprites/standing/heads/question.png")
image strade surprised = im.Composite(
    (794, 720),
    (0, 0), "images/sprites/standing/bases/standing.png",
    (270, 0), "images/sprites/standing/heads/surprised.png")
image strade relaxed = im.Composite(
    (794, 720),
    (0, 0), "images/sprites/standing/bases/leftarmdown.png",
    (270, 0), "images/sprites/standing/heads/relaxed.png")
image strade smile = im.Composite(
    (794, 720),
    (0, 0), "images/sprites/standing/bases/standing.png",
    (270, 0), "images/sprites/standing/heads/smile.png")
image strade bigsmile = im.Composite(
    (794, 720),
    (0, 0), "images/sprites/standing/bases/standing.png",
    (270, 0), "images/sprites/standing/heads/bigsmile.png")
image strade knowing = im.Composite(
    (794, 720),
    (0, 0), "images/sprites/standing/bases/standing.png",
    (270, 0), "images/sprites/standing/heads/knowing.png")
image strade bored = im.Composite(
    (794, 720),
    (0, 0), "images/sprites/standing/bases/standing.png",
    (270, 0), "images/sprites/standing/heads/bored.png")
image strade thinking = im.Composite(
    (794, 720),
    (0, 0), "images/sprites/standing/bases/leftarmdown.png",
    (270, 0), "images/sprites/standing/heads/thinking.png")
image strade shy = "images/sprites/standing/shy.png"
image strade laughing = im.Composite(
    (794, 720),
    (0, 0), "images/sprites/standing/bases/shouldersup.png",
    (270, 0), "images/sprites/standing/heads/laughing.png")
image strade camremote = im.Composite(
    (794, 720),
    (0, 0), "images/sprites/standing/bases/camremote.png",
    (270, 0), "images/sprites/standing/heads/meansmirk.png")
image strade cry = im.Composite(
    (794, 720),
    (0, 0), "images/sprites/standing/bases/tiltleft.png",
    (270, 0), "images/sprites/standing/heads/tiltleft_cry.png")
image strade apologetic = im.Composite(
    (794, 720),
    (0, 0), "images/sprites/standing/bases/tiltleft.png",
    (270, 0), "images/sprites/standing/heads/tiltleft_apologetic.png")
image strade sigh = im.Composite(
    (794, 720),
    (0, 0), "images/sprites/standing/bases/leftarmdown.png",
    (270, 0), "images/sprites/standing/heads/sigh.png")
image strade smirk = im.Composite(
    (794, 720),
    (0, 0), "images/sprites/standing/bases/tiltleft.png",
    (270, 0), "images/sprites/standing/heads/tiltleft_smirk.png")
image strade knife = im.Composite(
    (794, 720),
    (0, 0), "images/sprites/standing/bases/knife.png",
    (270, 0), "images/sprites/standing/heads/tiltright_lookdown.png")
image strade knife2 = im.Composite(
    (794, 720),
    (0, 0), "images/sprites/standing/bases/knife.png",
    (270, 0), "images/sprites/standing/heads/tiltright_manic.png")
image strade lookdown = im.Composite(
    (794, 720),
    (0, 0), "images/sprites/standing/bases/standing.png",
    (270, 0), "images/sprites/standing/heads/lookdown.png")
image strade interested = im.Composite(
    (794, 720),
    (0, 0), "images/sprites/standing/bases/standing.png",
    (270, 0), "images/sprites/standing/heads/interested.png")
image strade manic = im.Composite(
    (794, 720),
    (0, 0), "images/sprites/standing/bases/knife.png",
    (270, 0), "images/sprites/standing/heads/tiltright_interested.png")
image strade granola lookdown = im.Composite(
    (794, 720),
    (0, 0), "images/sprites/standing/bases/granola.png",
    (270, 0), "images/sprites/standing/heads/tiltright_lookdown.png")
image strade granola thinking = im.Composite(
    (794, 720),
    (0, 0), "images/sprites/standing/bases/granola.png",
    (270, 0), "images/sprites/standing/heads/tiltright_thinking.png")
image strade granola knowing = im.Composite(
    (794, 720),
    (0, 0), "images/sprites/standing/bases/granola.png",
    (270, 0), "images/sprites/standing/heads/tiltright_knowing.png")
image strade granola interested = im.Composite(
    (794, 720),
    (0, 0), "images/sprites/standing/bases/granola.png",
    (270, 0), "images/sprites/standing/heads/tiltright_interested.png")
image strade granola manic = im.Composite(
    (794, 720),
    (0, 0), "images/sprites/standing/bases/granola.png",
    (270, 0), "images/sprites/standing/heads/tiltright_manic.png")
image strade granola laughing = im.Composite(
    (794, 720),
    (0, 0), "images/sprites/standing/bases/granola.png",
    (270, 0), "images/sprites/standing/heads/tiltright_laugh.png")
image strade hiddenhands = im.Composite(
    (794, 720),
    (0, 0), "images/sprites/standing/bases/hiddenhands.png",
    (270, 0), "images/sprites/standing/heads/knowing.png")
image strade drillchoice = im.Composite(
    (794, 720),
    (0, 0), "images/sprites/standing/bases/drill.png",
    (270, 0), "images/sprites/standing/heads/lookleft.png")
image strade hammerchoice = im.Composite(
    (794, 720),
    (0, 0), "images/sprites/standing/bases/hammer.png",
    (270, 0), "images/sprites/standing/heads/lookright.png")
image strade hammerinterested = im.Composite(
    (794, 720),
    (0, 0), "images/sprites/standing/bases/hammer.png",
    (270, 0), "images/sprites/standing/heads/interested.png")
image strade bothchoice = im.Composite(
    (794, 720),
    (0, 0), "images/sprites/standing/bases/neither.png",
    (270, 0), "images/sprites/standing/heads/bored.png")
image strade bothknowing = im.Composite(
    (794, 720),
    (0, 0), "images/sprites/standing/bases/neither.png",
    (270, 0), "images/sprites/standing/heads/knowing.png")
image strade bothmeansmirk = im.Composite(
    (794, 720),
    (0, 0), "images/sprites/standing/bases/neither.png",
    (270, 0), "images/sprites/standing/heads/meansmirk.png")
image strade bothsmile = im.Composite(
    (794, 720),
    (0, 0), "images/sprites/standing/bases/neither.png",
    (270, 0), "images/sprites/standing/heads/smile.png")
image strade turnedaround = "images/sprites/standing/turnedaround.png"
image strade turnedaround meme = "images/sprites/standing/turnedaround_meme.png"
image strade rumble = "images/sprites/standing/rumble.png"

image strade night = im.Composite(
    (794, 720),
    (0, 0), "images/sprites/standing/bases/nightlight.png",
    (270, 5), "images/sprites/standing/heads/night_neutral.png")
image strade night stare = im.Composite(
    (794, 720),
    (0, 0), "images/sprites/standing/bases/nightlight.png",
    (270, 5), "images/sprites/standing/heads/night_stare.png")
image strade night worry = im.Composite(
    (794, 720),
    (0, 0), "images/sprites/standing/bases/nightlight.png",
    (270, 5), "images/sprites/standing/heads/night_worry.png")
image strade night knowing = im.Composite(
    (794, 720),
    (0, 0), "images/sprites/standing/bases/nightlight.png",
    (270, 5), "images/sprites/standing/heads/night_knowing.png")
image strade night thinking = im.Composite(
    (794, 720),
    (0, 0), "images/sprites/standing/bases/nightlight.png",
    (270, 5), "images/sprites/standing/heads/night_thinking.png")
image strade nightblue knowing = im.Composite(
    (794, 720),
    (0, 0), "images/sprites/standing/bases/night.png",
    (270, 5), "images/sprites/standing/heads/nightblue_knowing.png")
image strade night question = im.Composite(
    (794, 720),
    (0, 0), "images/sprites/standing/bases/nightlight.png",
    (270, 5), "images/sprites/standing/heads/night_question.png")
image strade night smirk = im.Composite(
    (794, 720),
    (0, 0), "images/sprites/standing/bases/nightlight.png",
    (270, 5), "images/sprites/standing/heads/night_smirk.png")
image strade night meansmirk = im.Composite(
    (794, 720),
    (0, 0), "images/sprites/standing/bases/nightlight.png",
    (270, 5), "images/sprites/standing/heads/night_meansmirk.png")
image strade night smile = im.Composite(
    (794, 720),
    (0, 0), "images/sprites/standing/bases/nightlight.png",
    (270, 5), "images/sprites/standing/heads/night_smile.png")
image strade night surprise = im.Composite(
    (794, 720),
    (0, 0), "images/sprites/standing/bases/nightlight.png",
    (270, 5), "images/sprites/standing/heads/night_surprised.png")
image strade night laugh = im.Composite(
    (794, 720),
    (0, 0), "images/sprites/standing/bases/nightlight_shouldersup.png",
    (270, 5), "images/sprites/standing/heads/night_laugh.png")
image strade nightblue laugh = im.Composite(
    (794, 720),
    (0, 0), "images/sprites/standing/bases/night_shouldersup.png",
    (270, 5), "images/sprites/standing/heads/nightblue_laugh.png")
image strade night warm = im.Composite(
    (794, 720),
    (0, 0), "images/sprites/standing/bases/nightlight.png",
    (270, 5), "images/sprites/standing/heads/night_warm.png")
image strade nightblue warm = im.Composite(
    (794, 720),
    (0, 0), "images/sprites/standing/bases/night.png",
    (270, 5), "images/sprites/standing/heads/nightblue_warm.png")
image strade knee = im.Composite(
    (1280, 720),
    (0, 0), "images/sprites/knee/bases/knee.png",
    (460, 0), "images/sprites/knee/heads/neutral.png")
image strade knee gentle = im.Composite(
    (1280, 720),
    (0, 0), "images/sprites/knee/bases/knee.png",
    (460, 0), "images/sprites/knee/heads/gentle.png")
image strade knee gentleblush = im.Composite(
    (1280, 720),
    (0, 0), "images/sprites/knee/bases/knee.png",
    (460, 0), "images/sprites/knee/heads/gentleblush.png")
image strade knee wistful = im.Composite(
    (1280, 720),
    (0, 0), "images/sprites/knee/bases/knee.png",
    (460, 0), "images/sprites/knee/heads/wistful.png")
image strade knee laugh = im.Composite(
    (1280, 720),
    (0, 0), "images/sprites/knee/bases/knee.png",
    (460, 0), "images/sprites/knee/heads/laugh.png")
image strade knee thinking = im.Composite(
    (1280, 720),
    (0, 0), "images/sprites/knee/bases/knee.png",
    (460, 0), "images/sprites/knee/heads/thinking.png")
image strade knee sadistic = im.Composite(
    (1280, 720),
    (0, 0), "images/sprites/knee/bases/knee.png",
    (460, 0), "images/sprites/knee/heads/sadistic.png")
image strade knee serious = im.Composite(
    (1280, 720),
    (0, 0), "images/sprites/knee/bases/knee.png",
    (460, 0), "images/sprites/knee/heads/serious.png")
image strade knee knife = im.Composite(
    (1280, 720),
    (0, 0), "images/sprites/knee/bases/knife.png",
    (460, 0), "images/sprites/knee/heads/sadistic.png")
image strade knee knifethink = im.Composite(
    (1280, 720),
    (0, 0), "images/sprites/knee/bases/knife.png",
    (460, 0), "images/sprites/knee/heads/thinking.png")

image strade close = im.Composite(
    (1280, 720),
    (0, 0), "images/sprites/close/bases/close.png",
    (650, 0), "images/sprites/close/heads/neutral.png")
image strade close lookdown = im.Composite(
    (1280, 720),
    (0, 0), "images/sprites/close/bases/close.png",
    (650, 0), "images/sprites/close/heads/lookdown_smirk.png")
image strade close knife = im.Composite(
    (1280, 720),
    (0, 0), "images/sprites/close/bases/close.png",
    (650, 0), "images/sprites/close/heads/lookdown_smirk.png",
    (0, 0), "images/sprites/close/bases/knife.png")
image strade close cut = im.Composite(
    (1280, 720),
    (0, 0), "images/sprites/close/bases/close.png",
    (650, 0), "images/sprites/close/heads/lookdown_manic.png")
image strade close manic = im.Composite(
    (1280, 720),
    (0, 0), "images/sprites/close/bases/close.png",
    (650, 0), "images/sprites/close/heads/manic.png")
image strade close laugh = im.Composite(
    (1280, 720),
    (0, 0), "images/sprites/close/bases/close.png",
    (650, 0), "images/sprites/close/heads/laugh.png")
image strade close surprised = im.Composite(
    (1280, 720),
    (0, 0), "images/sprites/close/bases/close.png",
    (650, 0), "images/sprites/close/heads/surprised.png")
image strade close slutty = im.Composite(
    (1280, 720),
    (0, 0), "images/sprites/close/bases/close.png",
    (650, 0), "images/sprites/close/heads/slutty.png")
image strade close sad = im.Composite(
    (1280, 720),
    (0, 0), "images/sprites/close/bases/close.png",
    (650, 0), "images/sprites/close/heads/sad.png")
image strade close cry = im.Composite(
    (1280, 720),
    (0, 0), "images/sprites/close/bases/close.png",
    (650, 0), "images/sprites/close/heads/cry.png")
image strade close bored = im.Composite(
    (1280, 720),
    (0, 0), "images/sprites/close/bases/close.png",
    (650, 0), "images/sprites/close/heads/bored.png")
image strade close worried = im.Composite(
    (1280, 720),
    (0, 0), "images/sprites/close/bases/close.png",
    (650, 0), "images/sprites/close/heads/worried.png")
image strade close nervous = im.Composite(
    (1280, 720),
    (0, 0), "images/sprites/close/bases/close.png",
    (650, 0), "images/sprites/close/heads/nervous.png")
image strade close devastated = im.Composite(
    (1280, 720),
    (0, 0), "images/sprites/close/bases/close.png",
    (650, 0), "images/sprites/close/heads/devastated.png")
image strade close blush = im.Composite(
    (1280, 720),
    (0, 0), "images/sprites/close/bases/close.png",
    (650, 0), "images/sprites/close/heads/blush.png")
image strade close thinking = im.Composite(
    (1280, 720),
    (0, 0), "images/sprites/close/bases/close.png",
    (650, 0), "images/sprites/close/heads/thinking.png")
image strade close sadistic = im.Composite(
    (1280, 720),
    (0, 0), "images/sprites/close/bases/close.png",
    (650, 0), "images/sprites/close/heads/sadistic.png")
image strade close question = im.Composite(
    (1280, 720),
    (0, 0), "images/sprites/close/bases/close.png",
    (650, 0), "images/sprites/close/heads/question.png")
image strade close intense = im.Composite(
    (1280, 720),
    (0, 0), "images/sprites/close/bases/close.png",
    (650, 0), "images/sprites/close/heads/intense.png")
image strade close intense2 = im.Composite(
    (1280, 720),
    (0, 0), "images/sprites/close/bases/close.png",
    (650, 0), "images/sprites/close/heads/intense2.png")
image strade close syringe = im.Composite(
    (1280, 720),
    (0, 0), "images/sprites/close/bases/close.png",
    (650, 0), "images/sprites/close/heads/serious.png",
    (0, 0), "images/sprites/close/bases/syringe.png")
image strade close syringe2 = im.Composite(
    (1280, 720),
    (0, 0), "images/sprites/close/bases/close.png",
    (0, 0), "images/sprites/close/bases/touch.png",
    (650, 0), "images/sprites/close/heads/serious.png")
image strade close syringe3 = im.Composite(
    (1280, 720),
    (0, 0), "images/sprites/close/bases/close.png",
    (650, 0), "images/sprites/close/heads/serious2.png")
image strade close annoyed = im.Composite(
    (1280, 720),
    (0, 0), "images/sprites/close/bases/close.png",
    (650, 0), "images/sprites/close/heads/annoyed.png")
image strade close annoyedsmile = im.Composite(
    (1280, 720),
    (0, 0), "images/sprites/close/bases/close.png",
    (650, 0), "images/sprites/close/heads/annoyedsmile.png")
image strade close angry = im.Composite(
    (1280, 720),
    (0, 0), "images/sprites/close/bases/close.png",
    (650, 0), "images/sprites/close/heads/angry.png")
image strade close angry2 = im.Composite(
    (1280, 720),
    (0, 0), "images/sprites/close/bases/close.png",
    (650, 0), "images/sprites/close/heads/angry2.png")
image strade close angry3 = im.Composite(
    (1280, 720),
    (0, 0), "images/sprites/close/bases/close.png",
    (650, 0), "images/sprites/close/heads/angry3.png")
image strade close serious = im.Composite(
    (1280, 720),
    (0, 0), "images/sprites/close/bases/close.png",
    (650, 0), "images/sprites/close/heads/serious.png")
image strade close knifemouth = im.Composite(
    (1280, 720),
    (0, 0), "images/sprites/close/bases/close.png",
    (650, 0), "images/sprites/close/heads/neutral.png",
    (0, 0), "images/sprites/close/bases/knifepoint.png")
image strade close knifemouth2 = im.Composite(
    (1280, 720),
    (0, 0), "images/sprites/close/bases/close.png",
    (650, 0), "images/sprites/close/heads/sadistic.png",
    (0, 0), "images/sprites/close/bases/knifepoint.png")
image strade close knifemouth deep = im.Composite(
    (1280, 720),
    (0, 0), "images/sprites/close/bases/close.png",
    (650, 0), "images/sprites/close/heads/intense.png",
    (0, 0), "images/sprites/close/bases/touch.png")
image strade close knifemouth deep2 = im.Composite(
    (1280, 720),
    (0, 0), "images/sprites/close/bases/close.png",
    (650, 0), "images/sprites/close/heads/intense2.png",
    (0, 0), "images/sprites/close/bases/touch.png")
image strade close knifemouth surprised = im.Composite(
    (1280, 720),
    (0, 0), "images/sprites/close/bases/close.png",
    (650, 0), "images/sprites/close/heads/surprised.png",
    (0, 0), "images/sprites/close/bases/touch.png")
image strade close knifemouth manic = im.Composite(
    (1280, 720),
    (0, 0), "images/sprites/close/bases/close.png",
    (650, 0), "images/sprites/close/heads/manic.png",
    (0, 0), "images/sprites/close/bases/touch.png")
image strade close knifemouth thinking = im.Composite(
    (1280, 720),
    (0, 0), "images/sprites/close/bases/close.png",
    (650, 0), "images/sprites/close/heads/nervous.png",
    (0, 0), "images/sprites/close/bases/touch.png")
image strade close knifemouth horny = im.Composite(
    (1280, 720),
    (0, 0), "images/sprites/close/bases/close.png",
    (650, 0), "images/sprites/close/heads/horny.png",
    (0, 0), "images/sprites/close/bases/touch.png")
image strade close touch sadistic = im.Composite(
    (1280, 720),
    (0, 0), "images/sprites/close/bases/close.png",
    (650, 0), "images/sprites/close/heads/sadistic.png",
    (0, 0), "images/sprites/close/bases/touch.png")
image strade close drill = im.Composite(
    (1280, 720),
    (0, 0), "images/sprites/close/bases/close.png",
    (650, 0), "images/sprites/close/heads/slutty.png",
    (0, 0), "images/sprites/close/bases/drill.png")
image strade close drill blood = im.Composite(
    (1280, 720),
    (0, 0), "images/sprites/close/bases/close.png",
    (650, 0), "images/sprites/close/heads/slutty.png",
    (0, 0), "images/sprites/close/bases/drill_blood.png")
image strade close drill manic = im.Composite(
    (1280, 720),
    (0, 0), "images/sprites/close/bases/close.png",
    (650, 0), "images/sprites/close/heads/manic.png",
    (0, 0), "images/sprites/close/bases/drill.png")
image strade close drill lookdown_manic = im.Composite(
    (1280, 720),
    (0, 0), "images/sprites/close/bases/close.png",
    (650, 0), "images/sprites/close/heads/lookdown_manic.png",
    (0, 0), "images/sprites/close/bases/drill.png")
image strade close drill lookdown_smirk = im.Composite(
    (1280, 720),
    (0, 0), "images/sprites/close/bases/close.png",
    (650, 0), "images/sprites/close/heads/lookdown_smirk.png",
    (0, 0), "images/sprites/close/bases/drill.png")
image strade close drill lookdown_smirk blood = im.Composite(
    (1280, 720),
    (0, 0), "images/sprites/close/bases/close.png",
    (650, 0), "images/sprites/close/heads/lookdown_smirk.png",
    (0, 0), "images/sprites/close/bases/drill_blood.png")
image strade close drill sadistic = im.Composite(
    (1280, 720),
    (0, 0), "images/sprites/close/bases/close.png",
    (650, 0), "images/sprites/close/heads/sadistic.png",
    (0, 0), "images/sprites/close/bases/drill.png")

image strade bj = "images/sprites/bj.png"
image strade bj bulge = "images/sprites/bj_bulge.png"



image strade close2 = im.Composite(
    (1280, 981),
    (0, 0), "images/sprites/close2/bases/close2.png",
    (475, 0), "images/sprites/close2/heads/neutral.png")
image strade close2 chill = im.Composite(
    (1280, 981),
    (0, 0), "images/sprites/close2/bases/shouldersdown.png",
    (475, 0), "images/sprites/close2/heads/chill.png")
image strade close2 chill hairdown = im.Composite(
    (1280, 981),
    (0, 0), "images/sprites/close2/bases/shouldersdown.png",
    (475, 0), "images/sprites/close2/heads/chill_hairdown.png")
image strade close2 chillsmirk = im.Composite(
    (1280, 981),
    (0, 0), "images/sprites/close2/bases/shouldersdown.png",
    (475, 0), "images/sprites/close2/heads/chillsmirk.png")
image strade close2 lookdown = im.Composite(
    (1280, 981),
    (0, 0), "images/sprites/close2/bases/close2.png",
    (475, 0), "images/sprites/close2/heads/lookdown.png")
image strade close2 sadistic = im.Composite(
    (1280, 981),
    (0, 0), "images/sprites/close2/bases/shouldersup.png",
    (475, 0), "images/sprites/close2/heads/sadistic.png")
image strade close2 sadistic2 = im.Composite(
    (1280, 981),
    (0, 0), "images/sprites/close2/bases/shouldersup.png",
    (475, 0), "images/sprites/close2/heads/sadistic2.png")
image strade close2 warm = im.Composite(
    (1280, 981),
    (0, 0), "images/sprites/close2/bases/shouldersdown.png",
    (475, 0), "images/sprites/close2/heads/warm.png")
image strade close2 laugh = im.Composite(
    (1280, 981),
    (0, 0), "images/sprites/close2/bases/shouldersup.png",
    (475, 0), "images/sprites/close2/heads/laugh.png")
image strade close2 thinking = im.Composite(
    (1280, 981),
    (0, 0), "images/sprites/close2/bases/shouldersdown.png",
    (475, 0), "images/sprites/close2/heads/thinking.png")
image strade close2 question = im.Composite(
    (1280, 981),
    (0, 0), "images/sprites/close2/bases/shouldersdown.png",
    (475, 0), "images/sprites/close2/heads/question.png")
image strade close2 interested = im.Composite(
    (1280, 981),
    (0, 0), "images/sprites/close2/bases/shouldersdown.png",
    (475, 0), "images/sprites/close2/heads/interested.png")
image strade close2 surprised = im.Composite(
    (1280, 981),
    (0, 0), "images/sprites/close2/bases/shouldersdown.png",
    (475, 0), "images/sprites/close2/heads/surprised.png")
image strade close2 worried = im.Composite(
    (1280, 981),
    (0, 0), "images/sprites/close2/bases/shouldersup.png",
    (475, 0), "images/sprites/close2/heads/worried.png")
image strade close2 interested hairdown = im.Composite(
    (1280, 981),
    (0, 0), "images/sprites/close2/bases/shouldersdown.png",
    (475, 0), "images/sprites/close2/heads/interested_hairdown.png")
image strade close2 smile = im.Composite(
    (1280, 981),
    (0, 0), "images/sprites/close2/bases/close2.png",
    (475, 0), "images/sprites/close2/heads/smile.png")
image strade close2 sheepish = im.Composite(
    (1280, 981),
    (0, 0), "images/sprites/close2/bases/close2.png",
    (475, 0), "images/sprites/close2/heads/sheepish.png")
image strade close2 sheepish2 = im.Composite(
    (1280, 981),
    (0, 0), "images/sprites/close2/bases/close2.png",
    (475, 0), "images/sprites/close2/heads/sheepish2.png")
image strade close2 pensive = im.Composite(
    (1280, 981),
    (0, 0), "images/sprites/close2/bases/close2.png",
    (475, 0), "images/sprites/close2/heads/pensive.png")
image strade close2 panting = im.Composite(
    (1280, 981),
    (0, 0), "images/sprites/close2/bases/shouldersdown.png",
    (475, 0), "images/sprites/close2/heads/panting.png")
image strade close2 panting hairdown = im.Composite(
    (1280, 981),
    (0, 0), "images/sprites/close2/bases/shouldersdown.png",
    (475, 0), "images/sprites/close2/heads/panting_hairdown.png")
image strade close2 relaxed = im.Composite(
    (1280, 981),
    (0, 0), "images/sprites/close2/bases/shouldersdown.png",
    (475, 0), "images/sprites/close2/heads/relaxed.png")
image strade close2 knowing = im.Composite(
    (1280, 981),
    (0, 0), "images/sprites/close2/bases/close2.png",
    (475, 0), "images/sprites/close2/heads/knowing.png")
image strade close2 concentrating = im.Composite(
    (1280, 981),
    (0, 0), "images/sprites/close2/bases/shouldersdown.png",
    (475, 0), "images/sprites/close2/heads/concentrating.png")
image strade close2 concentrating hairdown = im.Composite(
    (1280, 981),
    (0, 0), "images/sprites/close2/bases/shouldersdown.png",
    (475, 0), "images/sprites/close2/heads/concentrating_hairdown.png")
image strade close2 smirk = im.Composite(
    (1280, 981),
    (0, 0), "images/sprites/close2/bases/shouldersdown.png",
    (475, 0), "images/sprites/close2/heads/smirk.png")
image strade close2 manic = im.Composite(
    (1280, 981),
    (0, 0), "images/sprites/close2/bases/close2.png",
    (475, 0), "images/sprites/close2/heads/manic.png")
image strade close2 blush = im.Composite(
    (1280, 981),
    (0, 0), "images/sprites/close2/bases/shouldersdown.png",
    (475, 0), "images/sprites/close2/heads/blush.png")
image strade close2 blush2 = im.Composite(
    (1280, 981),
    (0, 0), "images/sprites/close2/bases/shouldersdown.png",
    (475, 0), "images/sprites/close2/heads/blush2.png")
image strade close2 granola = im.Composite(
    (1280, 981),
    (0, 0), "images/sprites/close2/bases/granola.png",
    (475, 0), "images/sprites/close2/heads/neutral.png")
image strade close2 granola sheepish = im.Composite(
    (1280, 981),
    (0, 0), "images/sprites/close2/bases/granola.png",
    (475, 0), "images/sprites/close2/heads/pensive.png")
image strade close2 granola smirk = im.Composite(
    (1280, 981),
    (0, 0), "images/sprites/close2/bases/granola.png",
    (475, 0), "images/sprites/close2/heads/smirk.png")
image strade close2 granola give = im.Composite(
    (1280, 981),
    (0, 0), "images/sprites/close2/bases/touch.png",
    (475, 0), "images/sprites/close2/heads/chill.png")
image strade close2 granola give2 = im.Composite(
    (1280, 981),
    (0, 0), "images/sprites/close2/bases/touch.png",
    (475, 0), "images/sprites/close2/heads/chillsmirk.png")
image strade close2 granola give3 = im.Composite(
    (1280, 981),
    (0, 0), "images/sprites/close2/bases/touch.png",
    (475, 0), "images/sprites/close2/heads/interested.png")
image strade close2 touch = im.Composite(
    (1280, 981),
    (0, 0), "images/sprites/close2/bases/touch.png",
    (475, 0), "images/sprites/close2/heads/neutral.png")
image strade close2 touch smirk = im.Composite(
    (1280, 981),
    (0, 0), "images/sprites/close2/bases/touch.png",
    (475, 0), "images/sprites/close2/heads/smirk.png")
image strade close2 touch knowing = im.Composite(
    (1280, 981),
    (0, 0), "images/sprites/close2/bases/touch.png",
    (475, 0), "images/sprites/close2/heads/knowing.png")
image strade close2 touch blush = im.Composite(
    (1280, 981),
    (0, 0), "images/sprites/close2/bases/touch.png",
    (475, 0), "images/sprites/close2/heads/blush.png")
image strade close2 touch blush2 = im.Composite(
    (1280, 981),
    (0, 0), "images/sprites/close2/bases/touch.png",
    (475, 0), "images/sprites/close2/heads/blush2.png")
image strade close2 granola laugh = im.Composite(
    (1280, 981),
    (0, 0), "images/sprites/close2/bases/touch_shouldersup.png",
    (475, 0), "images/sprites/close2/heads/laugh.png")
image strade close2 granola question = im.Composite(
    (1280, 981),
    (0, 0), "images/sprites/close2/bases/granola.png",
    (475, 0), "images/sprites/close2/heads/question.png")
image strade close2 hammer = im.Composite(
    (1280, 981),
    (0, 0), "images/sprites/close2/bases/hammerhold.png",
    (475, 0), "images/sprites/close2/heads/neutral.png")
image strade close2 hammerup = im.Composite(
    (1280, 981),
    (0, 0), "images/sprites/close2/bases/hammerup.png",
    (475, 0), "images/sprites/close2/heads/neutral.png")
image strade close2 hammer thinking = im.Composite(
    (1280, 981),
    (0, 0), "images/sprites/close2/bases/hammerhold.png",
    (475, 0), "images/sprites/close2/heads/thinking.png")
image strade close2 hammer interested = im.Composite(
    (1280, 981),
    (0, 0), "images/sprites/close2/bases/hammerhold.png",
    (475, 0), "images/sprites/close2/heads/interested.png")
image strade close2 hammer smile = im.Composite(
    (1280, 981),
    (0, 0), "images/sprites/close2/bases/hammerhold.png",
    (475, 0), "images/sprites/close2/heads/smile.png")
image strade close2 hammer chill = im.Composite(
    (1280, 981),
    (0, 0), "images/sprites/close2/bases/hammerhold.png",
    (475, 0), "images/sprites/close2/heads/chill.png")
image strade close2 hammerup sadistic = im.Composite(
    (1280, 981),
    (0, 0), "images/sprites/close2/bases/hammerup.png",
    (475, 0), "images/sprites/close2/heads/sadistic2.png")
image strade close2 hammerup sadistic2 = im.Composite(
    (1280, 981),
    (0, 0), "images/sprites/close2/bases/hammerup.png",
    (475, 0), "images/sprites/close2/heads/sadistic.png")
image strade close2 hammerup interested = im.Composite(
    (1280, 981),
    (0, 0), "images/sprites/close2/bases/hammerup.png",
    (475, 0), "images/sprites/close2/heads/interested.png")
image strade close2 hammerup chillsmirk = im.Composite(
    (1280, 981),
    (0, 0), "images/sprites/close2/bases/hammerup.png",
    (475, 0), "images/sprites/close2/heads/chillsmirk.png")
image strade close2 hammerup lookdown = im.Composite(
    (1280, 981),
    (0, 0), "images/sprites/close2/bases/hammerup.png",
    (475, 0), "images/sprites/close2/heads/lookdown.png")
image strade close2 screw = im.Composite(
    (1280, 981),
    (0, 0), "images/sprites/close2/bases/screw.png",
    (475, 0), "images/sprites/close2/heads/neutral.png")
image strade close2 battery = im.Composite(
    (1280, 981),
    (0, 0), "images/sprites/close2/bases/battery.png",
    (475, 0), "images/sprites/close2/heads/neutral.png")
image strade close2 battery chill = im.Composite(
    (1280, 981),
    (0, 0), "images/sprites/close2/bases/battery.png",
    (475, 0), "images/sprites/close2/heads/chill.png")
image strade close2 battery chillsmirk = im.Composite(
    (1280, 981),
    (0, 0), "images/sprites/close2/bases/battery.png",
    (475, 0), "images/sprites/close2/heads/chillsmirk.png")
image strade close2 fingerlick1 = "images/sprites/close2/close2_fingerlick_1.png"
image strade close2 fingerlick2 = "images/sprites/close2/close2_fingerlick_2.png"
image strade close2 fingerlick3 = "images/sprites/close2/close2_fingerlick_3.png"
image strade close2 fingerlick4 = "images/sprites/close2/close2_fingerlick_4.png"
image strade close2 fingerlick5 = "images/sprites/close2/close2_fingerlick_5.png"
image strade close2 fingerlick6 = "images/sprites/close2/close2_fingerlick_6.png"
image strade close2 fingerlick7 = "images/sprites/close2/close2_fingerlick_7.png"
image strade close2 fingerlick8 = "images/sprites/close2/close2_fingerlick_8.png"
image strade close2 fingerlick9 = "images/sprites/close2/close2_fingerlick_9.png"
image strade close2 fingerlick10 = "images/sprites/close2/close2_fingerlick_10.png"
image strade close2 pushback = "images/sprites/close2/close2_pushback.png"
image strade close2 alcohol1 = "images/sprites/close2/close2_alcohol_1.png"
image strade close2 alcohol2 = "images/sprites/close2/close2_alcohol_2.png"
image strade grabbing = im.Composite(
    (1280, 720),
    (0, 0), "images/sprites/grabbing/bases/neutral.png",
    (0, 0), "images/sprites/grabbing/heads/neutral.png")
image strade grabbing sadistic = im.Composite(
    (1280, 720),
    (0, 0), "images/sprites/grabbing/bases/neutral.png",
    (0, 0), "images/sprites/grabbing/heads/sadistic.png")
image strade grabbing manic = im.Composite(
    (1280, 720),
    (0, 0), "images/sprites/grabbing/bases/neutral.png",
    (0, 0), "images/sprites/grabbing/heads/manic.png")
image strade grabbing panting = im.Composite(
    (1280, 720),
    (0, 0), "images/sprites/grabbing/bases/neutral.png",
    (0, 0), "images/sprites/grabbing/heads/panting.png")
image strade grabbing question = im.Composite(
    (1280, 720),
    (0, 0), "images/sprites/grabbing/bases/neutral.png",
    (0, 0), "images/sprites/grabbing/heads/question.png")
image strade grabbing clench = im.Composite(
    (1280, 720),
    (0, 0), "images/sprites/grabbing/bases/neutral.png",
    (0, 0), "images/sprites/grabbing/heads/clench.png")
image strade grabbing warm = im.Composite(
    (1280, 720),
    (0, 0), "images/sprites/grabbing/bases/neutral.png",
    (0, 0), "images/sprites/grabbing/heads/warm.png")
image strade grabbing chill = im.Composite(
    (1280, 720),
    (0, 0), "images/sprites/grabbing/bases/neutral.png",
    (0, 0), "images/sprites/grabbing/heads/chill.png")
image strade grabbing armsdown = im.Composite(
    (1280, 720),
    (0, 0), "images/sprites/grabbing/bases/armsdown.png",
    (0, 0), "images/sprites/grabbing/heads/neutral.png")
image strade grabbing armsdown angry = im.Composite(
    (1280, 720),
    (0, 0), "images/sprites/grabbing/bases/armsdown.png",
    (0, 0), "images/sprites/grabbing/heads/angry.png")
image strade grabbing armsdown chill = im.Composite(
    (1280, 720),
    (0, 0), "images/sprites/grabbing/bases/armsdown.png",
    (0, 0), "images/sprites/grabbing/heads/chill.png")
image strade grabbing armsdown question = im.Composite(
    (1280, 720),
    (0, 0), "images/sprites/grabbing/bases/armsdown.png",
    (0, 0), "images/sprites/grabbing/heads/question.png")
image strade grabbing armsdown horny = im.Composite(
    (1280, 720),
    (0, 0), "images/sprites/grabbing/bases/armsdown.png",
    (0, 0), "images/sprites/grabbing/heads/horny.png")
image strade grabbing armsdown sadistic = im.Composite(
    (1280, 720),
    (0, 0), "images/sprites/grabbing/bases/armsdown.png",
    (0, 0), "images/sprites/grabbing/heads/sadistic.png")
image strade grabbing armsdown clench = im.Composite(
    (1280, 720),
    (0, 0), "images/sprites/grabbing/bases/armsdown.png",
    (0, 0), "images/sprites/grabbing/heads/clench.png")
image strade grabbing armsdown warm = im.Composite(
    (1280, 720),
    (0, 0), "images/sprites/grabbing/bases/armsdown.png",
    (0, 0), "images/sprites/grabbing/heads/warm.png")
image strade grabbing armsdown relaxed = im.Composite(
    (1280, 720),
    (0, 0), "images/sprites/grabbing/bases/armsdown.png",
    (0, 0), "images/sprites/grabbing/heads/relaxed.png")
image strade grabbing armsdown laugh = im.Composite(
    (1280, 720),
    (0, 0), "images/sprites/grabbing/bases/armsdown.png",
    (0, 0), "images/sprites/grabbing/heads/laugh.png")
image strade grabbing armsdown lookdown = im.Composite(
    (1280, 720),
    (0, 0), "images/sprites/grabbing/bases/armsdown.png",
    (0, 0), "images/sprites/grabbing/heads/lookdown.png")
image strade grabbing armsdown lookdown_surprised = im.Composite(
    (1280, 720),
    (0, 0), "images/sprites/grabbing/bases/armsdown.png",
    (0, 0), "images/sprites/grabbing/heads/lookdown_surprised.png")
image strade grabbing armsdown bored = im.Composite(
    (1280, 720),
    (0, 0), "images/sprites/grabbing/bases/armsdown.png",
    (0, 0), "images/sprites/grabbing/heads/bored.png")
image strade grabbing armsdown lick = im.Composite(
    (1280, 720),
    (0, 0), "images/sprites/grabbing/bases/armsdown.png",
    (0, 0), "images/sprites/grabbing/heads/lick.png",
    (0, 0), "images/sprites/grabbing/bases/stickyhand.png")
image strade grabbing armsdown lickchill = im.Composite(
    (1280, 720),
    (0, 0), "images/sprites/grabbing/bases/armsdown.png",
    (0, 0), "images/sprites/grabbing/heads/chill.png",
    (0, 0), "images/sprites/grabbing/bases/stickyhand.png")
image strade stabbed1 = im.Composite(
    (1280, 720),
    (0, 0), "images/sprites/grabbing/bases/armsdown.png",
    (0, 0), "images/sprites/grabbing/heads/shocked.png",
    (0, 0), "images/sprites/grabbing/bases/stabbed.png")
image strade stabbed2 = im.Composite(
    (1280, 720),
    (0, 0), "images/sprites/grabbing/bases/armsdown.png",
    (0, 0), "images/sprites/grabbing/heads/shocked.png",
    (0, 0), "images/sprites/grabbing/bases/stabbed2.png")
image strade stabbed3 = im.Composite(
    (1280, 720),
    (0, 0), "images/sprites/grabbing/bases/onearmup.png",
    (0, 0), "images/sprites/grabbing/heads/shocked2.png",
    (0, 0), "images/sprites/grabbing/bases/stabbed3.png")
image strade stabbed4 = im.Composite(
    (1280, 720),
    (0, 0), "images/sprites/grabbing/bases/onearmup.png",
    (0, 0), "images/sprites/grabbing/heads/rage.png",
    (0, 0), "images/sprites/grabbing/bases/stabbed4.png")
image strade stabbed5 = im.Composite(
    (1280, 720),
    (0, 0), "images/sprites/grabbing/bases/bleeding.png",
    (0, 0), "images/sprites/grabbing/heads/manic.png")

image strade self = "images/sprites/self_neutral.png"
image strade self excited = "images/sprites/self_excited.png"
image strade self blush = "images/sprites/self_blush.png"
image self hand down = "images/sprites/self_hand_down.png"
image self hand up = "images/sprites/self_hand_up.png"
image self hand stab = "images/sprites/self_hand_stab.png"
image mc legs = "images/sprites/self_mcbase.png"
image mc legs stitches = "images/sprites/self_mcbase_stitches.png"
image cut1 = "images/sprites/self_cut_1.png"
image cut2 = "images/sprites/self_cut_2.png"
image cut3 = "images/sprites/self_cut_3.png"

image strade knifestruggle = "images/sprites/knifestruggle.png"
image strade knifestruggleanim:
    "images/sprites/knifestruggle.png"
    pause 3.0
    "images/sprites/knifestruggle2.png"
image strade night food = "images/sprites/night_food.png"
image strade night food smile = "images/sprites/night_food_smile.png"
image strade night food teasing = "images/sprites/night_food_teasing.png"

image strade hammerdrill = ConditionSwitch(
    "hammerdrillexp == 1 and hammerdrillside == 1", "images/sprites/choice_1_left.png",
    "hammerdrillexp == 1 and hammerdrillside == 2", "images/sprites/choice_1_right.png",
    "hammerdrillexp == 2 and hammerdrillside == 1", "images/sprites/choice_2_left.png",
    "hammerdrillexp == 2 and hammerdrillside == 2", "images/sprites/choice_2_right.png",
    "hammerdrillexp == 3 and hammerdrillside == 1", "images/sprites/choice_3_left.png",
    "hammerdrillexp == 3 and hammerdrillside == 2", "images/sprites/choice_3_right.png",
    "True", "images/sprites/choice_1_left.png")
image tableshadow = "images/bgs/bg_bar_tablecover.png"
image women = "images/bgs/bg_bar_sil_women.png"
image man = "images/bgs/bg_bar_sil_man.png"
image bartender = "images/bgs/bg_bar_sil_bartender.png"
image bartender strade = "images/bgs/bg_bar_sil_strade.png"
image emptybeer = "images/sprites/intro/emptybeer.png"
image stradebeer = "images/sprites/intro/stradebeer.png"
image mcbeer one = "images/sprites/intro/mcbeer_1.png"
image mcbeer two = "images/sprites/intro/mcbeer_2.png"
image mcbeer three = "images/sprites/intro/mcbeer_3.png"
image mcbeer four = "images/sprites/intro/mcbeer_4.png"
image mcbeer five = "images/sprites/intro/mcbeer_5.png"
image mcbeer six = "images/sprites/intro/mcbeer_6.png"
image mcbeer five meme = "images/sprites/intro/mcbeer_5_meme.png"
image mcbeer six meme = "images/sprites/intro/mcbeer_6_meme.png"
image mcsoda one = "images/sprites/intro/mcsoda_1.png"
image mcsoda two = "images/sprites/intro/mcsoda_2.png"
image strade intro = "images/sprites/intro/bases/neutral.png"
image strade intro sil = "images/sprites/intro/bases/neutral_sil.png"
image strade intro question = "images/sprites/intro/bases/question.png"
image strade intro surprised = "images/sprites/intro/bases/surprise.png"
image strade intro adoring = "images/sprites/intro/bases/adoring.png"
image strade intro knowing = "images/sprites/intro/bases/knowing.png"
image strade intro thinking = "images/sprites/intro/bases/thinking.png"
image strade intro laughing = "images/sprites/intro/bases/laughing.png"
image strade intro sad = "images/sprites/intro/bases/sympathy.png"
image strade intro bigsmile = "images/sprites/intro/bases/bigsmile.png"
image strade intro concerned = "images/sprites/intro/bases/concerned.png"
image strade intro suspicious = "images/sprites/intro/bases/suspicious.png"
image strade intro gettingup = "images/sprites/intro/bases/standing.png"

image side strade = "images/sprites/side_neutral.png"
image side strade cute = "images/sprites/side_cute.png"
image side strade surprised = "images/sprites/side_surprised.png"
image side strade loving = "images/sprites/side_loving.png"
image side strade interested = "images/sprites/side_interested.png"
image side strade sadistic = "images/sprites/side_sadistic.png"
image side strade relaxed = "images/sprites/side_relaxed.png"
image side strade shocked = "images/sprites/side_shocked.png"
image side strade sad = "images/sprites/side_sad.png"
image side strade examining = "images/sprites/side_examining.png"
image side strade laugh = "images/sprites/side_laugh.png"
image side strade knowing = "images/sprites/side_knowing.png"
image side strade threat = "images/sprites/side_threat.png"
image side strade concentrate = "images/sprites/side_concentrate.png"
image side strade question = "images/sprites/side_question.png"
image side strade breathy = "images/sprites/side_breathy.png"
image side strade breathy2 = "images/sprites/side_breathy2.png"
image side strade unhinged = "images/sprites/side_unhinged.png"
image side strade worried = "images/sprites/side_worried.png"
image side strade scream = "images/sprites/side_scream.png"
image side strade intro wet = "images/sprites/side_bar_wet.png"
image side strade intro wet laughing = "images/sprites/side_bar_wet_laughing.png"
image side strade intro wet leer = "images/sprites/side_bar_wet_leer.png"
image side strade intro wet smirk = "images/sprites/side_bar_wet_smirk.png"
image side strade intro wet horny = "images/sprites/side_bar_wet_horny.png"
image side strade intro wet hurt = "images/sprites/side_bar_wet_hurt.png"
image side strade night = "images/sprites/side_night_neutral.png"
image side strade stairs = "images/sprites/side_stairs.png"
image side strade night stab = "images/sprites/side_night_stab.png"
image side strade night question = "images/sprites/side_night_question.png"
image side strade night accuse = "images/sprites/side_night_accuse.png"
image side strade night sadistic = "images/sprites/side_night_sadistic.png"
image side strade night sadistic special = "images/sprites/side_night_sadistic_special.png"
image side strade night warm = "images/sprites/side_night_warm.png"
image side strade night cold = "images/sprites/side_night_cold.png"
image side strade night cold special = "images/sprites/side_night_cold_special.png"
image side strade night horny = "images/sprites/side_night_horny.png"
image side strade night horny2 = "images/sprites/side_night_horny2.png"
image side strade night torture smug = "images/sprites/side_night_torture_smug.png"
image side strade night torture wistful = "images/sprites/side_night_torture_wistful.png"
image side strade night torture fear = "images/sprites/side_night_torture_fear.png"
image side strade night torture terror = "images/sprites/side_night_torture_terror.png"
image side strade night torture pleading = "images/sprites/side_night_torture_pleading.png"
image side strade night spare nervous = "images/sprites/side_night_spare_nervous.png"
image side strade night spare scream = "images/sprites/side_night_spare_scream.png"
image side strade night combustion wistful = "images/sprites/side_night_combustion_wistful.png"
image side strade night concentrate = "images/sprites/side_night_concentrate.png"
image side strade night surprise = "images/sprites/side_night_surprise.png"
image side strade weld = "images/sprites/side_weld.png"
image side strade weld eyes = "images/sprites/side_weld_eyes.png"
image side strade empty = Null()

image side ren = "images/sprites/side_ren.png"
image side ren empty = Null()
image side ren miserable = "images/sprites/side_ren_miserable.png"
image side ren worried = "images/sprites/side_ren_worried.png"
image side ren cold = "images/sprites/side_ren_cold.png"
image side ren scared = "images/sprites/side_ren_scared.png"
image side ren scared down = "images/sprites/side_ren_scared_down.png"
image side ren disgust = "images/sprites/side_ren_disgust.png"
image side ren upset = "images/sprites/side_ren_upset.png"
image side ren horny = "images/sprites/side_ren_horny.png"
image side ren horny2 = "images/sprites/side_ren_horny2.png"

image strade medkit = "images/sprites/medkit.png"
image strade night1 ambush:
    xsize 1280
    ysize 720
    "images/sprites/night1_ambush.png"
image strade chinknife:
    xsize 1280
    ysize 1122
    "images/cgs/cg_strade_chinknife.png"
image strade stabbing1:
    xsize 1280
    ysize 720
    "images/cgs/cg_strade_stabbing1.png"
image strade stabbing2:
    xsize 1280
    ysize 720
    "images/cgs/cg_strade_stabbing2.png"
image strade stabbing3:
    xsize 1280
    ysize 720
    "images/cgs/cg_strade_stabbing3.png"
image strade stabbing4:
    xsize 1280
    ysize 720
    "images/cgs/cg_strade_stabbing4.png"

image stairs = "images/cgs/cg_strade_stairs.png"
image strade stairs = "images/cgs/cg_strade_stairs_strade.png"
image strade stairfall = "images/sprites/night_stairs.png"
image strade stairfall sideeye = "images/sprites/night_stairs_sideeye.png"
image strade stairfall pity = "images/sprites/night_stairs_pity.png"
image strade stairfall laugh = "images/sprites/night_stairs_laugh.png"
image strade stairfall surprise = "images/sprites/night_stairs_surprise.png"
image strade stairfall lookdown = "images/sprites/night_stairs_lookdown.png"
image strade stairfall watching = "images/sprites/night_stairs_watching.png"
image strade stairfall crying = "images/sprites/night_stairs_crying.png"
image strade stairfall relief = "images/sprites/night_stairs_relief.png"
image strade stairfall nostrade = "images/sprites/night_stairs_nostrade.png"
image strade stairfall blush = "images/sprites/night_stairs_blush.png"
image strade stairfall sadistic = "images/sprites/night_stairs_sadistic.png"
image strade stairfall sadistic2 = "images/sprites/night_stairs_sadistic2.png"

image night1 wallstab = "images/sprites/night1_wallstab.png"

image strade night2 = "images/sprites/night2.png"
image strade night2 surprised = "images/sprites/night2_surprised.png"
image strade night2 interested = "images/sprites/night2_interested.png"
image strade night2 rensmirk = "images/sprites/night2_rensmirk.png"
image strade night2 renlove = "images/sprites/night2_renlove.png"
image strade night2 laugh = "images/sprites/night2_laugh.png"
image strade night2 remote1 = "images/sprites/night2_remote1.png"
image strade night2 remote2 = "images/sprites/night2_remote2.png"
image strade night2 noncon = "images/sprites/night2_noncon.png"
image strade night2 noncon surprised = "images/sprites/night2_noncon_surprised.png"
image strade night2 noncon knife = "images/sprites/night2_noncon_knife.png"
image strade night2 noncon lookup = "images/sprites/night2_noncon_lookup.png"
image strade night2 noncon smirk = "images/sprites/night2_noncon_smirk.png"
image strade night2 noncon special = "images/cgs/cg_threesome.png"
image strade night2 noncon meme = "images/sprites/night2_noncon_meme.png"
image strade night2 noncon meme2 = "images/sprites/night2_noncon_meme2.png"
image strade night2 oversee = "images/sprites/night2_oversee.png"
image strade night2 oversee mc = "images/sprites/night2_oversee_mc.png"
image strade night2 oversee laugh = "images/sprites/night2_oversee_laugh.png"
image strade night2 oversee surprised = "images/sprites/night2_oversee_surprised.png"
image strade night2 oversee happy = "images/sprites/night2_oversee_happy.png"
image strade night2 oversee command = "images/sprites/night2_oversee_command.png"
image strade night2 oversee serious = "images/sprites/night2_oversee_serious.png"
image strade night2 oversee thinking = "images/sprites/night2_oversee_thinking.png"
image strade night2 oversee kill:
    xsize 1280
    ysize 720
    "images/sprites/night2_oversee_kill.png"
image strade night2 oversee axe = "images/sprites/night2_oversee_axe.png"
image strade night2 oversee axe2 = "images/sprites/night2_oversee_axe2.png"
image strade night2 oversee axe annoyed = "images/sprites/night2_oversee_axe_annoyed.png"
image strade night2 oversee axe chill = "images/sprites/night2_oversee_axe_chill.png"
image strade night2 oversee axe chill ren = "images/sprites/night2_oversee_axe_chill_ren.png"
image strade night2 axe = "images/sprites/night2_axe.png"
image strade night2 axe2 = "images/sprites/night2_axe2.png"
image strade night2 stabbed = "images/sprites/night2_stabbed.png"
image strade night2 stabbed2 = "images/sprites/night2_stabbed2.png"
image strade night2 stabbed lookright = "images/sprites/night2_stabbed_lookright.png"
image strade night2 killed = "images/sprites/night2_killed.png"
image strade night2 killed2 = "images/sprites/night2_killed2.png"


image strade stomp = "images/sprites/stomp.png"
image strade stomp surprised = "images/sprites/stomp_surprised.png"
image strade stomp smile = "images/sprites/stomp_smile.png"
image strade stomp hesitate = "images/sprites/stomp_hesitate.png"
image strade stomp question = "images/sprites/stomp_question.png"
image strade stomp press = "images/sprites/stomp_press.png"
image strade stomp press smile = "images/sprites/stomp_press_smile.png"
image strade stomp press sadistic = "images/sprites/stomp_press_sadistic.png"
image strade stomp press question = "images/sprites/stomp_press_question.png"
image strade stomp neck:
    "images/sprites/stomp_neck.png"
    ysize 720
    xsize 1280
image strade stomp neck2:
    "images/sprites/stomp_neck2.png"
    ysize 720
    xsize 1280
image strade stomp neck3:
    "images/sprites/stomp_neck3.png"
    ysize 720
    xsize 1280
image strade cigar1 = "images/sprites/combustion_cigar_1.png"
image strade specialcigar1 = "images/sprites/combustionspecial_cigar_1.png"
image strade cigar2 = "images/sprites/combustion_cigar_2.png"
image strade specialcigar2 = "images/sprites/combustionspecial_cigar_2.png"
image strade specialcigar2 talk = "images/sprites/combustionspecial_cigar_2_talk.png"
image strade cigar3 = "images/sprites/combustion_cigar_3.png"
image strade specialcigar3 = "images/sprites/combustionspecial_cigar_3.png"
image strade specialcigar3 notalk = "images/sprites/combustionspecial_cigar_3_notalk.png"
image strade specialcigar3 talk1 = "images/sprites/combustionspecial_cigar_3_talk1.png"
image strade specialcigar3 talk2 = "images/sprites/combustionspecial_cigar_3_talk2.png"
image strade specialcigar3 talk3 = "images/sprites/combustionspecial_cigar_3_talk3.png"
image strade cigar4 = "images/sprites/combustion_cigar_4.png"
image strade cigar5 = "images/sprites/combustion_cigar_5.png"
image strade cigar6 = "images/sprites/combustion_cigar_6.png"
image strade specialcigar6 = "images/sprites/combustionspecial_cigar_6.png"
image strade ringgag = "images/sprites/combustion_ringgag.png"
image strade ringgag special = "images/sprites/combustion_ringgagspecial.png"
image strade gaspour1 = "images/sprites/combustion_gaspour1.png"
image strade gaspour2 = "images/sprites/combustion_gaspour2.png"
image strade gaspour1 special = "images/sprites/combustion_gaspour1_special.png"
image strade gaspour2 special = "images/sprites/combustion_gaspour2_special.png"
image strade combustion noncon = "images/sprites/combustion_noncon.png"
image strade combustion noncon special = "images/sprites/combustion_noncon_special.png"
image strade combustion noncon calm = "images/sprites/combustion_noncon_calm.png"
image strade combustion noncon calm special = "images/sprites/combustion_noncon_calmspecial.png"
image strade combustion noncon surprised = "images/sprites/combustion_noncon_surprised.png"
image strade combustion noncon moan = "images/sprites/combustion_noncon_moan.png"
image strade combustion noncon moan special = "images/sprites/combustion_noncon_moan_special.png"
image strade combustion noncon moan2 = "images/sprites/combustion_noncon_moan2.png"
image strade combustion noncon moan2 special = "images/sprites/combustion_noncon_moan2_special.png"
image strade combustion noncon cum = "images/sprites/combustion_noncon_cum.png"
image strade combustion noncon cum special = "images/sprites/combustion_noncon_cum_special.png"
image strade combustion lean1 = "images/sprites/combustion_lean1.png"
image strade combustion lean1 special = "images/sprites/combustion_lean1_special.png"
image strade combustion annoyed = "images/sprites/combustion_annoyed.png"
image strade combustion annoyed special = "images/sprites/combustion_annoyed_special.png"
image strade combustion lean2 = "images/sprites/combustion_lean2.png"
image strade combustion lean2 special = "images/sprites/combustion_lean2_special.png"
image strade combustion lean3 = "images/sprites/combustion_lean3.png"
image strade combustion lean3 special = "images/sprites/combustion_lean3_special.png"
image strade combustion lean3 end = "images/sprites/combustion_lean3_end.png"
image strade combustion lean3 special end = "images/sprites/combustion_lean3_special_end.png"
image strade combustion lean3 meme = "images/sprites/combustion_lean3_meme.png"
image strade combustion lean3 special meme = "images/sprites/combustion_lean3_special_meme.png"
image strade combustion lean3 end meme = "images/sprites/combustion_lean3_end_meme.png"
image strade combustion lean3 special end meme = "images/sprites/combustion_lean3_special_end_meme.png"
image strade combustion smoke1 = "images/sprites/combustion_smoke1.png"
image strade combustion smoke1 special = "images/sprites/combustion_smoke1_special.png"
image strade combustion smoke2 = "images/sprites/combustion_smoke2.png"
image strade combustion smoke2 special = "images/sprites/combustion_smoke2_special.png"

image strade couch sleep = "images/cgs/cg_couch_sleep.png"
image strade couch sleep eyesopen = "images/cgs/cg_couch_sleep_eyesopen.png"
image strade couch zipties1 = "images/cgs/cg_couch_zipties_1.png"
image strade couch zipties2 = "images/cgs/cg_couch_zipties_2.png"
image strade couch zipties3 = "images/cgs/cg_couch_zipties_3.png"
image strade couch zipties4 = "images/cgs/cg_couch_zipties_4.png"
image strade couch zipties knife1 = "images/cgs/cg_couch_zipties_knife1.png"
image strade couch zipties knife2 = "images/cgs/cg_couch_zipties_knife2.png"
image strade couch zipties knife3 = "images/cgs/cg_couch_zipties_knife3.png"
image strade couch zipties knife4 = "images/cgs/cg_couch_zipties_knife4.png"
image strade couch zipties knife5 = "images/cgs/cg_couch_zipties_5.png"
image strade couch zipties knife6 = "images/cgs/cg_couch_zipties_6.png"
image strade couch zipties knife7 = "images/cgs/cg_couch_zipties_7.png"
image strade couch zipties knife8 = "images/cgs/cg_couch_zipties_8.png"
image strade couch zipties knife9 = "images/cgs/cg_couch_zipties_9.png"
image strade couch zipties knife10 = "images/cgs/cg_couch_zipties_10.png"
image strade couch zipties torture1 = "images/cgs/cg_couch_zipties_torture1.png"
image strade couch zipties torture2 = "images/cgs/cg_couch_zipties_torture2.png"
image strade couch zipties torture3 = "images/cgs/cg_couch_zipties_torture3.png"
image strade couch zipties torture4 = "images/cgs/cg_couch_zipties_torture4.png"
image strade couch zipties torture5 = "images/cgs/cg_couch_zipties_torture5.png"
image strade couch zipties torture twist = "images/cgs/cg_couch_zipties_torture_twist.png"
image strade couch zipties torture twist2 = "images/cgs/cg_couch_zipties_torture_twist2.png"
image strade couch zipties torture justice1 = "images/cgs/cg_couch_zipties_torture_justice1.png"
image strade couch zipties torture justice2 = "images/cgs/cg_couch_zipties_torture_justice2.png"
image strade couch zipties torture justice3 = "images/cgs/cg_couch_zipties_torture_justice3.png"
image strade couch zipties torture justice4 = "images/cgs/cg_couch_zipties_torture_justice4.png"
image strade couch gutting1 = "images/cgs/cg_couch_gutting1.png"
image strade couch gutting2 = "images/cgs/cg_couch_gutting2.png"
image strade couch gutting3 = "images/cgs/cg_couch_gutting3.png"
image strade couch gutting4 = "images/cgs/cg_couch_gutting4.png"
image strade couch gutting5 = "images/cgs/cg_couch_gutting5.png"
image strade couch gutting6 = "images/cgs/cg_couch_gutting6.png"
image strade couch gutting7 = "images/cgs/cg_couch_gutting7.png"
image strade couch gutting8 = "images/cgs/cg_couch_gutting8.png"
image strade couch gutting9 = "images/cgs/cg_couch_gutting9.png"
image strade couch gutting10 = "images/cgs/cg_couch_gutting10.png"
image strade couch gutting11 = "images/cgs/cg_couch_gutting11.png"
image strade couch gutting12 = "images/cgs/cg_couch_gutting12.png"
image strade couch gutting13 = "images/cgs/cg_couch_gutting13.png"
image strade couch gutting14 = "images/cgs/cg_couch_gutting14.png"
image strade couch gutting15 = "images/cgs/cg_couch_gutting15.png"
image strade couch gutting16 = "images/cgs/cg_couch_gutting16.png"
image strade couch gutting17 = "images/cgs/cg_couch_gutting17.png"
image strade couch gutting18 = "images/cgs/cg_couch_gutting18.png"
image strade couch gutting19 = "images/cgs/cg_couch_gutting19.png"
image strade couch gutting20 = "images/cgs/cg_couch_gutting20.png"
image strade couch gutting21 = "images/cgs/cg_couch_gutting21.png"
image strade couch gutting22 = "images/cgs/cg_couch_gutting22.png"
image strade couch killstab prep = "images/cgs/cg_couch_killstab_prep.png"
image strade couch killstab = "images/cgs/cg_couch_killstab.png"
image strade couch killstab2 = "images/cgs/cg_couch_killstab2.png"
image strade couch killstab3 = "images/cgs/cg_couch_killstab3.png"
image strade couch killstab4 = "images/cgs/cg_couch_killstab4.png"
image strade couch spare confused = "images/cgs/cg_couch_spare_confused.png"
image strade couch spare explain = "images/cgs/cg_couch_spare_explain.png"
image strade couch spare explain2 = "images/cgs/cg_couch_spare_explain2.png"
image strade couch knife = "images/cgs/cg_couch_knife.png"
image strade couch knife stab = "images/cgs/cg_couch_knife_stab.png"
image strade couch knife pinned = "images/cgs/cg_couch_knife_pinned.png"
image strade couch knife pinchoke = "images/cgs/cg_couch_knife_pinchoke.png"
image strade couch knife pinchoke2 = "images/cgs/cg_couch_knife_pinchoke2.png"
image strade couch knife pinchoke3 = "images/cgs/cg_couch_knife_pinchoke3.png"
image strade couch knife pinchoke4 = "images/cgs/cg_couch_knife_pinchoke4.png"
image strade couch spare awake = "images/cgs/cg_couch_spare_awake.png"
image strade couch spare awake no = "images/cgs/cg_couch_spare_awake_no.png"
image strade couch spare awake dragging = "images/cgs/cg_couch_spare_awake_drag.png"
image strade couch spare awake dragging2 = "images/cgs/cg_couch_spare_awake_drag2.png"
image strade couch spare awake dragging3 = "images/cgs/cg_couch_spare_awake_drag3.png"
image strade couch lay = "images/cgs/cg_couch_lay.png"
image strade couch lay question = "images/cgs/cg_couch_lay_question.png"
image strade couch lay serious = "images/cgs/cg_couch_lay_serious.png"
image strade couch lay joy = "images/cgs/cg_couch_lay_joy.png"
image strade couch lay laugh = "images/cgs/cg_couch_lay_laugh.png"
image strade couch lay love = "images/cgs/cg_couch_lay_love.png"
image strade couch lay relax = "images/cgs/cg_couch_lay_relax.png"
image strade couch lay surprise = "images/cgs/cg_couch_lay_surprise.png"
image strade couchsex pin = "images/cgs/cg_couchsex_pin.png"
image strade couchsex pin2 = "images/cgs/cg_couchsex_pin2.png"
image strade couchsex underwear = "images/cgs/cg_couchsex_underwear.png"
image strade couchsex oral1 = "images/cgs/cg_couchsex_oral1.png"
image strade couchsex oral2 = "images/cgs/cg_couchsex_oral2.png"
image strade couchsex oral3 = "images/cgs/cg_couchsex_oral3.png"
image strade couchsex oral4 = "images/cgs/cg_couchsex_oral4.png"
image strade couchsex oral5 = "images/cgs/cg_couchsex_oral5.png"
image strade couchsex oral6 = "images/cgs/cg_couchsex_oral6.png"
image strade couchsex oral7 = "images/cgs/cg_couchsex_oral7.png"
image strade couchsex meme1 = "images/cgs/cg_couchsex_meme1.png"
image strade couchsex meme2 = "images/cgs/cg_couchsex_meme2.png"

image strade collar = ConditionSwitch(
    "meme == True", "images/cgs/cg_collar_meme.png",
    "True", "images/cgs/cg_collar.png")
image strade collar2 = ConditionSwitch(
    "meme == True", "images/cgs/cg_collar2_meme.png",
    "True", "images/cgs/cg_collar2.png")
image strade collar3 = ConditionSwitch(
    "meme == True", "images/cgs/cg_collar3_meme.png",
    "True", "images/cgs/cg_collar3.png")
image strade collar4 = ConditionSwitch(
    "meme == True", "images/cgs/cg_collar4_meme.png",
    "True", "images/cgs/cg_collar4.png")
image strade collar5 = ConditionSwitch(
    "meme == True", "images/cgs/cg_collar5_meme.png",
    "True", "images/cgs/cg_collar5.png")
image strade collar6 = ConditionSwitch(
    "meme == True", "images/cgs/cg_collar6_meme.png",
    "True", "images/cgs/cg_collar6.png")
image strade collar7 = ConditionSwitch(
    "meme == True", "images/cgs/cg_collar7_meme.png",
    "True", "images/cgs/cg_collar7.png")

image strade badend = "images/cgs/cg_badend.png"
image strade badend2 = "images/cgs/cg_badend2.png"
image strade badend3:
    "images/cgs/cg_badend3.png"
    xsize 1280
    ysize 720
image strade badend4:
    "images/cgs/cg_badend4.png"
    xsize 1280
    ysize 720
image strade badend5:
    "images/cgs/cg_badend5.png"
    xsize 1280
    ysize 720
image strade badend6:
    "images/cgs/cg_badend6.png"
    xsize 1280
    ysize 720
image strade badend7:
    "images/cgs/cg_badend7.png"
    xsize 1280
    ysize 720
image strade badend8:
    "images/cgs/cg_badend8.png"
    xsize 1280
    ysize 720
image strade badend9:
    "images/cgs/cg_badend9.png"
    xsize 1280
    ysize 801
image strade badend10:
    "images/cgs/cg_badend10.png"
    xsize 1280
    ysize 801
image strade badend11:
    "images/cgs/cg_badend11.png"
    xsize 1280
    ysize 801

image strade headhold = "images/sprites/headhold.png"
image strade headhold2 = "images/sprites/headhold2.png"
image strade headhold3 = "images/sprites/headhold3.png"
image strade headhold4 = "images/sprites/headhold4.png"
image strade headhold5 = "images/sprites/headhold5.png"
image strade headhold6 = "images/sprites/headhold6.png"
image strade headhold7 = "images/sprites/headhold7.png"
image strade headhold8 = "images/sprites/headhold8.png"
image strade headhold blushtouch = "images/sprites/headhold_blushtouch.png"
image strade headhold adoring = "images/sprites/headhold_adoring.png"
image strade headhold adoring2 = "images/sprites/headhold_adoring2.png"
image strade headhold adoring3 = "images/sprites/headhold_adoring3.png"
image strade headhold adoring4 = "images/sprites/headhold_adoring4.png"
image strade headhold adoring5 = "images/sprites/headhold_adoring5.png"
image strade headhold adoring6 = "images/sprites/headhold_adoring6.png"

image strade grind1 = "images/sprites/grind1.png"
image strade grind2 = "images/sprites/grind2.png"
image strade grind3 = "images/sprites/grind3.png"
image strade grind4 = "images/sprites/grind4.png"
image strade grind5 = "images/sprites/grind5.png"

image strade finalchoke1 = "images/cgs/cg_finalchoke1.png"
image strade finalchoke2 = "images/cgs/cg_finalchoke2.png"
image strade finalchoke3 = "images/cgs/cg_finalchoke3.png"
image strade finalchoke4 = "images/cgs/cg_finalchoke4.png"
image strade finalchoke5 = "images/cgs/cg_finalchoke5.png"
image strade finalchoke6 = "images/cgs/cg_finalchoke6.png"
image strade finalchoke7 = "images/cgs/cg_finalchoke7.png"
image strade finalchoke8 = "images/cgs/cg_finalchoke8.png"

image strade point = "images/sprites/sanity_point.png"
image strade sanity presenting:
    "images/sprites/sanity_presenting.png"
    xsize 1280
    ysize 720
image strade sanity presenting2:
    "images/sprites/sanity_presenting2.png"
    xsize 1280
    ysize 720
image strade sanity presenting3:
    "images/sprites/sanity_presenting3.png"
    xsize 1280
    ysize 720
image strade sanity jabbing:
    "images/sprites/sanity_jabbing.png"
    xsize 1280
    ysize 720
image strade sanity choke = "images/sprites/sanity_choke.png"

image strade quietdeath1 = "images/cgs/cg_quietdeath1.png"
image strade quietdeath2 = "images/cgs/cg_quietdeath2.png"
image strade quietdeath3 = "images/cgs/cg_quietdeath3.png"
image strade quietdeath4 = "images/cgs/cg_quietdeath4.png"
image strade quietdeath5 = "images/cgs/cg_quietdeath5.png"
image strade quietdeath6 = "images/cgs/cg_quietdeath6.png"
image strade quietdeath7 = "images/cgs/cg_quietdeath7.png"
image strade quietdeath8 = "images/cgs/cg_quietdeath8.png"
image strade quietdeath9 = "images/cgs/cg_quietdeath9.png"

image strade lovedeath1 = "images/cgs/cg_lovedeath1.png"
image strade lovedeath2 = "images/cgs/cg_lovedeath2.png"
image strade lovedeath3 = "images/cgs/cg_lovedeath3.png"
image strade lovedeath4 = "images/cgs/cg_lovedeath4.png"
image strade lovedeath5 = "images/cgs/cg_lovedeath5.png"
image strade lovedeath6 = "images/cgs/cg_lovedeath6.png"
image strade lovedeath7 = "images/cgs/cg_lovedeath7.png"
image strade lovedeath8 = "images/cgs/cg_lovedeath8.png"
image strade lovedeath8 blood = "images/cgs/cg_lovedeath8_blood.png"
image strade lovedeath9 = "images/cgs/cg_lovedeath9.png"
image strade lovedeath10 = "images/cgs/cg_lovedeath10.png"
image strade lovedeath11 = "images/cgs/cg_lovedeath11.png"
image strade lovedeath12 = "images/cgs/cg_lovedeath12.png"
image strade lovedeath13 = "images/cgs/cg_lovedeath13.png"
image strade lovedeath14 = "images/cgs/cg_lovedeath14.png"
image strade lovedeath15 = "images/cgs/cg_lovedeath15.png"

image strade memedeathpose = "images/sprites/meme_deathpose.png"

image computer upload = "images/cgs/cg_computer_upload.png"
image computer anna1 = "images/cgs/cg_computer_anna1.png"
image computer anna2 = "images/cgs/cg_computer_anna2.png"
image computer anna3 = "images/cgs/cg_computer_anna3.png"
image computer anna4 = "images/cgs/cg_computer_anna4.png"
image computer anna5 = "images/cgs/cg_computer_anna5.png"
image computer anna6 = "images/cgs/cg_computer_anna6.png"
image computer anna7 = "images/cgs/cg_computer_anna7.png"
image computer anna8 = "images/cgs/cg_computer_anna8.png"
image computer anna9 = "images/cgs/cg_computer_anna9.png"
image computer anna10 = "images/cgs/cg_computer_anna10.png"
image computer anna11 = "images/cgs/cg_computer_anna11.png"
image computer anna12 = "images/cgs/cg_computer_anna12.png"
image computer anna13 = "images/cgs/cg_computer_anna13.png"
image computer anna14 = "images/cgs/cg_computer_anna14.png"
image computer end = "images/cgs/cg_computer_end.png"
image computer meme1 = "images/cgs/cg_computer_meme1.png"
image computer meme2 = "images/cgs/cg_computer_meme2.png"

image saw zoomed:
    "images/cgs/cg_strade_tablesaw_1.png"
    xsize 1280
    ysize 720
image saw:
    "images/cgs/cg_strade_tablesaw_2.png"
    xsize 1280
    ysize 720
image saw move:
    "images/cgs/cg_strade_tablesaw_2_move.png"
    xsize 1280
    ysize 720
image saw bloody:
    "images/cgs/cg_strade_tablesaw_3.png"
    xsize 1280
    ysize 720
image sawhands = "images/sprites/sawhands_1.png"
image sawhands2 = "images/sprites/sawhands_2.png"
image sawhands3 = "images/sprites/sawhands_3.png"

image ren = "images/sprites/ren_standing.png"
image ren nosy:
    "images/sprites/ren_nosy.png"
    xsize 1280
    ysize 720
image ren pill:
    "images/sprites/ren_pill.png"
    xsize 1280
    ysize 720
image ren backingaway = "images/sprites/ren_backingaway.png"
image ren staring = "images/sprites/ren_staring.png"
image ren lookaway = "images/sprites/ren_lookaway.png"
image ren annoyed = "images/sprites/ren_annoyed.png"
image ren surprised = "images/sprites/ren_surprised.png"
image ren surpriselookaway:
    "images/sprites/ren_surprised.png"
    pause 1.0
    "images/sprites/ren_lookaway.png"
image ren defensive = "images/sprites/ren_defensive.png"
image ren incredulous = "images/sprites/ren_incredulous.png"
image ren relaxed = "images/sprites/ren_relaxed.png"
image ren angry = "images/sprites/ren_angry.png"
image ren lookdown = "images/sprites/ren_lookdown.png"
image ren collar = "images/sprites/ren_collar.png"
image ren sad = "images/sprites/ren_sad.png"
image ren defeated = "images/sprites/ren_defeated.png"
image ren rueful = "images/sprites/ren_rueful.png"
image ren shrugging = "images/sprites/ren_shrugging.png"
image ren miserable = "images/sprites/ren_miserable.png"
image ren broken = "images/sprites/ren_break.png"
image ren squint = "images/sprites/ren_squint.png"
image ren smile = "images/sprites/ren_smile.png"
image ren left = "images/sprites/ren_left.png"
image ren left sorry = "images/sprites/ren_left_sorry.png"
image ren left surprised = "images/sprites/ren_left_surprised.png"
image ren left surprised2 = "images/sprites/ren_left_surprised2.png"
image ren left angry = "images/sprites/ren_left_angry.png"
image ren left frustrated = "images/sprites/ren_left_frustrated.png"
image ren left shocked = "images/sprites/ren_left_shocked.png"
image ren left hurt = "images/sprites/ren_left_hurt.png"
image ren left hurt2 = "images/sprites/ren_left_hurt2.png"
image ren left cold = "images/sprites/ren_left_cold.png"
image ren left cold2 = "images/sprites/ren_left_cold2.png"
image ren left avoid = "images/sprites/ren_left_avoid.png"
image ren left afraid = "images/sprites/ren_left_afraid.png"
image ren noncon = "images/sprites/ren_noncon.png"
image ren noncon reluctant = "images/sprites/ren_noncon_reluctant.png"
image ren noncon away = "images/sprites/ren_noncon_away.png"
image ren noncon away nolegs = "images/sprites/ren_noncon_away_nolegs.png"
image ren noncon after = "images/sprites/ren_noncon_after.png"
image ren noncon after nolegs = "images/sprites/ren_noncon_after_nolegs.png"
image ren noncon2 = "images/sprites/ren_noncon2.png"
image ren noncon2 closed = "images/sprites/ren_noncon2_closed.png"
image ren noncon2 pin = "images/sprites/ren_noncon2_pin.png"
image ren noncon2 pin look = "images/sprites/ren_noncon2_pin_look.png"
image ren noncon2 choke = "images/sprites/ren_noncon2_choke.png"
image ren noncon2 choke2 = "images/sprites/ren_noncon2_choke2.png"
image ren noncon2 nut = "images/sprites/ren_noncon2_nut.png"
image ren noncon2 shame = "images/sprites/ren_noncon2_shame.png"
image ren noncon2 claws = "images/sprites/ren_noncon2_claws.png"
image ren noncon2 mangle = "images/sprites/ren_noncon2_mangle.png"
image ren noncon2 mangle2 = "images/sprites/ren_noncon2_mangle2.png"
image ren hit = "images/sprites/ren_hit.png"
image ren hitready = "images/sprites/ren_hitready.png"
image ren attackpole = "images/sprites/ren_attackpole.png"
image ren attackpole2 = "images/sprites/ren_attackpole2.png"
image ren beatdown = "images/sprites/ren_beatdown.png"
image ren beatdown fear = "images/sprites/ren_beatdown_fear.png"
image ren beatdown fear2 = "images/sprites/ren_beatdown_fear2.png"
image ren beatdown hold = "images/sprites/ren_beatdown_hold.png"
image ren beatdown angry = "images/sprites/ren_beatdown_angry.png"
image ren beatdown shame = "images/sprites/ren_beatdown_shame.png"
image ren beatdown cruel = "images/sprites/ren_beatdown_cruel.png"
image ren beatdown cruel2 = "images/sprites/ren_beatdown_cruel2.png"
image ren beatdown surprise = "images/sprites/ren_beatdown_surprise.png"
image ren beatdown surprise2 = "images/sprites/ren_beatdown_surprise2.png"
image ren beatdown consider = "images/sprites/ren_beatdown_consider.png"
image ren beatdown consider2 = "images/sprites/ren_beatdown_consider2.png"
image ren beatdown consider3 = "images/sprites/ren_beatdown_consider3.png"
image ren beatdown resign = "images/sprites/ren_beatdown_resign.png"
image ren beatdown cry = "images/sprites/ren_beatdown_cry.png"
image ren beatdown cry2 = "images/sprites/ren_beatdown_cry2.png"
image ren beatdown kill:
    xsize 1280
    ysize 720
    "images/sprites/ren_beatdown_kill.png"
image ren knifestruggle = "images/sprites/ren_knifestruggle.png"
image ren knifestruggleanim:
    "images/sprites/ren_knifestruggle.png"
    pause 3.5
    "images/sprites/ren_knifestrugglehard.png"
image ren knifestruggle2:
    "images/sprites/ren_knifestruggle2.png"
    xsize 1280
    ysize 720
image ren knifestruggle3:
    "images/sprites/ren_knifestruggle3.png"
    xsize 1280
    ysize 720
image ren knifestruggle4:
    "images/sprites/ren_knifestruggle4.png"
    xsize 1280
    ysize 720
image ren knifestrugglewin = "images/sprites/ren_knifestrugglewin.png"
image ren down = "images/sprites/ren_down.png"
image ren down2 = "images/sprites/ren_down2.png"
image ren down3 = "images/sprites/ren_down3.png"
image ren stabshock = "images/sprites/ren_stabshock.png"
image ren kill = "images/sprites/ren_kill.png"
image ren away = "images/sprites/ren_away.png"
image ren away turmoil = "images/sprites/ren_away_turmoil.png"
image ren away turn = "images/sprites/ren_away_turn.png"
image ren away scream = "images/sprites/ren_away_scream.png"
image ren knifeattack = "images/sprites/ren_knifeattack.png"
image ren knifeattack2 = "images/sprites/ren_knifeattack2.png"
image ren night3 surprised = "images/sprites/ren_night3_surprised.png"
image ren night3 surprised2 = "images/sprites/ren_night3_surprised2.png"
image ren night3 worried = "images/sprites/ren_night3_worried.png"
image ren night3 worried2 = "images/sprites/ren_night3_worried2.png"
image ren night3 protect = "images/sprites/ren_night3_protect.png"
image ren night3 protect2 = "images/sprites/ren_night3_protect2.png"
image ren night3 protect3 = "images/sprites/ren_night3_protect3.png"
image ren night3 attack = "images/sprites/ren_night3_attack.png"
image ren night3 attack2 = "images/sprites/ren_night3_attack2.png"
image ren teeth = "images/sprites/ren_teeth.png"
image ren night3 door silhouette = "images/cgs/cg_ren_night3_door_silhouette.png"
image ren night3 door surprised = "images/cgs/cg_ren_night3_door_surprised.png"
image ren night3 door surprised2 = "images/cgs/cg_ren_night3_door_surprised2.png"
image ren night3 door lookright = "images/cgs/cg_ren_night3_door_lookright.png"
image ren night3 door worried = "images/cgs/cg_ren_night3_door_worried.png"
image ren night3 door upset = "images/cgs/cg_ren_night3_door_upset.png"
image ren night3 door resolved = "images/cgs/cg_ren_night3_door_resolved.png"
image ren night3 door angry = "images/cgs/cg_ren_night3_door_angry.png"
image ren night3 door prelunge = "images/cgs/cg_ren_night3_door_prelunge.png"
image ren night3 door prelunge2 = "images/cgs/cg_ren_night3_door_prelunge2.png"
image ren night3 door shockstruggle:
    "images/cgs/cg_ren_night3_door_shockstruggle.png"
    pause 3.0
    "images/cgs/cg_ren_night3_door_shockstruggle2.png"
image ren night3 door shockstruggle win = "images/cgs/cg_ren_night3_door_shockstruggle_win.png"
image ren night3 door shocked = "images/cgs/cg_ren_night3_door_shocked.png"

image ren drain1 = "images/cgs/cg_ren_drain.png"
image ren drain2 = "images/cgs/cg_ren_drain2.png"

image straderen threat:
    "images/sprites/straderen_threat.png"
    xsize 1280
    ysize 720
image straderen threat2:
    "images/sprites/straderen_threat2.png"
    xsize 1280
    ysize 720
image straderen threat3:
    "images/sprites/straderen_threat3.png"
    xsize 1280
    ysize 720
image straderen threat4:
    "images/sprites/straderen_threat4.png"
    xsize 1280
    ysize 720
image straderen threat meme:
    "images/sprites/straderen_threat_meme.png"
    xsize 1280
    ysize 720

image basementdoor = "images/cgs/cg_strade_night3_door.png"
image basementdoor locked = "images/cgs/cg_strade_night3_door_locked.png"

image objects = "images/sprites/combustion_objects_1.png"
image objects next = "images/sprites/combustion_objects_2.png"
image objects jug = "images/sprites/combustion_objects_3.png"

image patreon = "images/effects/patreon.png"


image black:
    "images/bgs/bg_black.png"
image red:
    "images/bgs/bg_red.png"
image green:
    "images/bgs/bg_green.png"
image pitchblack:
    "#000000"
image darkgrey:
    "#222222"
image white:
    "#FFFFFF"
image rain:
    "images/bgs/bg_rain.png"
image rain night:
    "images/bgs/bg_rain_night.png"
image brickwall:
    "images/bgs/bg_brickwall.png"
image basement:
    "images/bgs/bg_basement.png"
    xanchor 0.5
    yanchor 0.5
    xalign 0.5
    yalign 0.5
    xsize 3840
    ysize 2160
image basement dark:
    "images/bgs/bg_basement_dark.png"
    xanchor 0.5
    yanchor 0.5
    xalign 0.5
    yalign 0.5
    xsize 3840
    ysize 2160
image basement filming:
    "images/bgs/bg_basement_filming.png"
    xanchor 0.5
    yanchor 0.5
    xalign 0.5
    yalign 0.5
    xsize 3840
    ysize 2160
image mancave:
    "images/bgs/bg_mancave.png"
image mancave nokeys:
    "images/bgs/bg_mancave_nokeys.png"
image mancave login:
    "images/bgs/bg_mancave_login.png"
image mancave dark:
    "images/bgs/bg_mancave_dark.png"
image mancave dark nokeys:
    "images/bgs/bg_mancave_dark_nokeys.png"
image mancave dark sleeper:
    "images/bgs/bg_mancave_dark_sleeper.png"
    xsize 1280
    ysize 720
image mancave dark corpse:
    "images/bgs/bg_mancave_dark_corpse.png"
image mancave dark corpse2:
    "images/bgs/bg_mancave_dark_corpse2.png"
image mancave interior:
    "images/bgs/bg_mancave_interior.png"
image fullscreensplatter one:
    "images/effects/effect_fullscreensplatter1.png"
image fullscreensplatter two:
    "images/effects/effect_fullscreensplatter2.png"
image fullscreensplatter three:
    "images/effects/effect_fullscreensplatter3.png"


define startmenudissolve = ImageDissolve("images/UI/startmenu_alphaguide.png", 1.5, ramplen=2)
define chainwipe = ImageDissolve("images/UI/transition_chainwipe.png", 1.0, ramplen=2)
define eyedissolve_open = ImageDissolve("images/UI/transition_eyewipe.jpg", 0.2, reverse=True, ramplen=256)
define eyedissolve_close = ImageDissolve("images/UI/transition_eyewipe.jpg", 0.2, ramplen=256)
define dripwipe = ImageDissolve("images/UI/transition_dripwipe.png", 1.5, ramplen=2)

image reward_diamond:
    contains:
        "images/UI/reward_diamond_base.png"
    contains:
        "images/UI/reward_diamond_1.png"
        alpha 0
        pause 2.35
        linear 0.02 alpha 1
        linear 0.1 alpha 0
        pause 0.15
        repeat
    contains:
        "images/UI/reward_diamond_2.png"
        alpha 0
        pause 2.4
        linear 0.02 alpha 1
        linear 0.1 alpha 0
        pause 0.1
        repeat
    contains:
        "images/UI/reward_diamond_3.png"
        alpha 0
        pause 2.45
        linear 0.02 alpha 1
        linear 0.1 alpha 0
        pause 0.05
        repeat
    contains:
        "images/UI/reward_diamond_4.png"
        alpha 0
        pause 2.5
        linear 0.02 alpha 1
        linear 0.1 alpha 0
        repeat
transform reward_diamond_location:
    ypos 26
    xpos 175
image musicroom_spin:
    "images/UI/musicroom_spin.png"
    xanchor 0.5
    yanchor 0.5
    xalign 0.5
    yalign 0.5
transform musicroom_spinner(spinamount=360, pulseamount=0.5):
    zoom 0.5
    parallel:
        linear (4*pulseamount) rotate spinamount
        rotate 0
        repeat
    parallel:
        easeout pulseamount zoom 0.8
        easein pulseamount zoom 0.5
        repeat
image lock_idle:
    "images/UI/lock_1.png"
    xanchor 0.5
    yanchor 0.5
    xalign 0.5
    yalign 0.5
image lock_hover:
    "images/UI/lock_2.png"
    xanchor 0.5
    yanchor 0.5
    xalign 0.5
    yalign 0.5
image lock_selected:
    "images/UI/lock_3.png"
    xanchor 0.5
    yanchor 0.5
    xalign 0.5
    yalign 0.5
    zoom 0.8
    alpha 1.0
    yoffset 10
    xoffset 100
    easein 0.1 zoom 1.0
    linear 0.25 alpha 0.0
image splash_static:
    "images/UI/splash_static.png"
image splash_glow:
    "images/UI/splash_greenglow.png"
image splash_swirl:
    "images/UI/splash_swirl.png"
image splash_diamond:
    "images/UI/splash_diamond.png"
image splash_logoknife:
    "images/UI/splash_logoknife.png"
image splash_logoskin:
    "images/UI/splash_logoskin.png"
image splash_AI:
    "images/UI/splash_AI.png"
    xalign 0.5
    yalign 0.5
    alpha 0.0
    linear 0.25 alpha 1.0
image splash_DMG:
    Text("DIRTYMURDERGAMES", size=50, color="#33cc00", font="images/fonts/kenzo_regular.ttf")
    xalign 0.5
    yalign 0.5
    yoffset -180
    alpha 0.0
    linear 0.5 alpha 1.0
image startmenu_cutout_startup:
    "images/UI/startmenu_cutout.png"
    xsize 1480
    ysize 924
image startmenu_cutout:
    "images/UI/startmenu_cutout.png"
    xsize 1480
    ysize 924
    pause 2.0
    block:
        easein_expo 1.0 xoffset -50
        pause 0.5
        easeout_expo 1.0 xoffset -25
        easein_expo 1.0 xoffset 0
        pause 0.5
        easeout_expo 1.0 xoffset -25
        repeat
image startmenu_cutout_bloody_startup:
    "images/UI/startmenu_cutout_bloody.png"
    xsize 1480
    ysize 924
    alpha 0
    linear 0.5 alpha 1.0
image startmenu_cutout_bloody:
    "images/UI/startmenu_cutout_bloody.png"
    xsize 1480
    ysize 924
    pause 2.0
    block:
        easein_expo 1.0 xoffset -50
        pause 0.5
        easeout_expo 1.0 xoffset -25
        easein_expo 1.0 xoffset 0
        pause 0.5
        easeout_expo 1.0 xoffset -25
        repeat
image startmenu_knifegreen_startup:
    "images/UI/startmenu_knifegreen.png"
    xsize 1480
    ysize 924
image startmenu_knifegreen:
    "images/UI/startmenu_knifegreen.png"
    xsize 1480
    ysize 924
    pause 2.0
    block:
        easein_expo 1.0 xoffset -50
        pause 0.5
        easeout_expo 1.0 xoffset -25
        easein_expo 1.0 xoffset 0
        pause 0.5
        easeout_expo 1.0 xoffset -25
        repeat
image startmenu_knifegreen_over:
    "images/UI/startmenu_knifegreen_over.png"
    xsize 1480
    ysize 924
    pause 2.0
    block:
        easein_expo 1.0 xoffset -50
        pause 0.5
        easeout_expo 1.0 xoffset -25
        easein_expo 1.0 xoffset 0
        pause 0.5
        easeout_expo 1.0 xoffset -25
        repeat
image startmenu_shine:
    "images/UI/startmenu_shine.png"
    xsize 1480
    ysize 924
    pause 2.0
    block:
        easein_expo 1.0 xoffset 300
        pause 0.5
        easeout_expo 1.0 xoffset -5
        easein_expo 1.0 xoffset -50
        pause 0.5
        easeout_expo 1.0 xoffset -5
        repeat
image startmenu_knifegreen_flash:
    contains:
        "images/UI/startmenu_knifegreen.png"
        xsize 1480
        ysize 924
        alpha 0.0
        pause 0.4
        alpha 1.0
    contains:
        "images/UI/startmenu_knifegreen_bright.png"
        xsize 1480
        ysize 924
        alpha 0.0
        easein 0.4 alpha 1.0
        easeout 0.5 alpha 0.0
image startmenu_titlefade:
    contains:
        Text("YOU KILL ME EVERY TIME", size=100, color="#000", font="images/fonts/spectrashell.otf")
        yanchor 0
        xanchor 0
        xpos 300
        ypos 17
        alpha 0.0
        easein 1.5 alpha 1.0
    contains:
        Text("YOU KILL ME EVERY TIME", size=100, color="#808080", font="images/fonts/spectrashell.otf")
        yanchor 0
        xanchor 0
        xpos 300
        ypos 10
        alpha 0.0
        easein 1.5 alpha 1.0
image startmenu_titleflash:
    contains:
        Text(": STRADE", size=100, color="#000", font="images/fonts/spectrashell.otf")
        yanchor 0
        xanchor 0
        xpos 995
        ypos 17
    contains:
        Text(": STRADE", size=100, color="#33cc00", font="images/fonts/spectrashell.otf")
        yanchor 0
        xanchor 0
        xpos 995
        ypos 10
        alpha 0.0
        pause 0.4
        alpha 1.0
    contains:
        Text(": STRADE", size=100, color="#a8ff00", font="images/fonts/spectrashell.otf")
        yanchor 0
        xanchor 0
        xpos 995
        ypos 10
        alpha 0.0
        easein 0.4 alpha 1.0
        easeout 0.5 alpha 0.0
image startmenu_statictitle:
    contains:
        Text("YOU KILL ME EVERY TIME", size=100, color="#000", font="images/fonts/spectrashell.otf")
        yanchor 0
        xanchor 0
        xpos 300
        ypos 17
    contains:
        Text("YOU KILL ME EVERY TIME", size=100, color="#808080", font="images/fonts/spectrashell.otf")
        yanchor 0
        xanchor 0
        xpos 300
        ypos 10
    contains:
        Text(": STRADE", size=100, color="#000", font="images/fonts/spectrashell.otf")
        yanchor 0
        xanchor 0
        xpos 995
        ypos 17
    contains:
        Text(": STRADE", size=100, color="#33cc00", font="images/fonts/spectrashell.otf")
        yanchor 0
        xanchor 0
        xpos 995
        ypos 10
image startmenu_basetexture_startup:
    "images/UI/startmenu_basetexture.png"
    xsize 1480
    ysize 924
image startmenu_basetexture:
    "images/UI/startmenu_basetexture.png"
    xsize 1480
    ysize 924
    pause 2.0
    block:
        easein_expo 1.0 xoffset -50
        pause 0.5
        easeout_expo 1.0 xoffset -25
        easein_expo 1.0 xoffset 0
        pause 0.5
        easeout_expo 1.0 xoffset -25
        repeat
image startmenu_basetexture_forburn:
    "images/UI/startmenu_basetexture_forburn.png"
    xsize 1480
    ysize 924
    pause 2.0
    block:
        easein_expo 1.0 xoffset -50
        pause 0.5
        easeout_expo 1.0 xoffset -25
        easein_expo 1.0 xoffset 0
        pause 0.5
        easeout_expo 1.0 xoffset -25
        repeat
image startmenu_basetexture_singleburn:
    "pitchblack"
    "green" with startmenudissolve
image startmenu_basetexture_doubleburn:
    pause 0.05
    "empty"
    "startmenu_basetexture_forburn" with startmenudissolve
    yalign 0.0
image startmenu_puddle:
    "images/UI/startmenu_puddle.png"
    xpos 750
    ypos 520
    alpha 0
    linear 0.5 alpha 1
    pause 1.5
    block:
        easein_expo 1.0 xoffset 3
        pause 0.5
        easeout_expo 1.0 xoffset 0
        easein_expo 1.0 xoffset -3
        pause 0.5
        easeout_expo 1.0 xoffset 0
        repeat
image startmenu_puddle_static:
    "images/UI/startmenu_puddle.png"
    xpos 750
    ypos 520
image diamond:
    "images/UI/diamond.png"
image green:
    "images/UI/green.png"
image gameframe:
    "images/UI/gameframe.png"
    xalign 0.5
    yalign 0.5
image deathdrip:
    "pitchblack"
    yoffset -720
    easeout_expo 1.0 yoffset 0
image deathdrip2:
    "empty"
    "pitchblack" with dripwipe
    easeout_expo 1.0 yoffset 720
image surviveline1:
    "white"
    transform_anchor True
    yanchor 0
    xanchor 0
    ysize 10
    xsize 1500
    rotate 19
    xpos -1500
    ypos 0
    pause 2.5
    easein_expo 0.2 xpos 0 ypos 0
    easein_expo 1.0 ypos 45 rotate 10
image surviveline2:
    "white"
    transform_anchor True
    yanchor 0
    xanchor 0
    ysize 10
    xsize 1500
    rotate 19
    xpos -1500
    ypos 0
    pause 2.5
    easein_expo 0.2 xpos 0 ypos 0
    easein_expo 1.0 ypos 450 rotate 10
image deathscreen_bg:
    "images/bgs/bg_mottledgrey.png"
    alpha 0.0
    linear 1.0 alpha 1.0
image unalivescreen_bg:
    "images/UI/colorswirl.png"
    alpha 0
    xanchor 0.5
    yanchor 0.5
    xalign 0.5
    yalign 0.5
    rotate 0
    parallel:
        linear 1.0 alpha 1.0
    parallel:
        block:
            rotate 0
            linear 4.0 rotate 360
            repeat
image unalived_sun:
    "images/UI/unalived_sun.png"
    alpha 0
    xanchor 0.5
    yanchor 0.5
    xalign 0.5
    yalign 0.5
    rotate 0
    pause 0.5
    parallel:
        linear 1.0 alpha 1.0
    parallel:
        block:
            rotate 0
            pause 0.5
            rotate -15
            pause 0.5
            repeat
image unalived_cloud1:
    "images/UI/unalived_cloud1.png"
    alpha 0
    xanchor 0.5
    yanchor 0.5
    xalign 0.5
    yalign 0.5
    rotate 0
    pause 0.5
    parallel:
        linear 1.0 alpha 1.0
    parallel:
        block:
            rotate 0
            pause 0.5
            rotate 10
            pause 0.5
            repeat
image unalived_cloud2:
    "images/UI/unalived_cloud2.png"
    alpha 0
    xanchor 0.5
    yanchor 0.5
    xalign 0.5
    yalign 0.5
    rotate 0
    pause 0.5
    parallel:
        linear 1.0 alpha 1.0
    parallel:
        block:
            rotate 0
            pause 0.5
            rotate -5
            pause 0.5
            repeat
image unalived_strade:
    "images/UI/unalived_strade1.png"
    alpha 0
    xanchor 0.5
    yanchor 1.0
    xalign 0.5
    yalign 1.0
    ysize 329
    pause 0.5
    parallel:
        linear 1.0 alpha 1.0
    parallel:
        block:
            easein_expo 0.5 ysize 300
            "images/UI/unalived_strade2.png"
            ysize 329
            easein_expo 0.5 ysize 300
            "images/UI/unalived_strade1.png"
            ysize 329
            repeat
image unalived_ren:
    "images/UI/unalived_ren1.png"
    alpha 0
    xanchor 0.5
    yanchor 1.0
    xalign 0.5
    yalign 1.0
    ysize 259
    pause 0.5
    parallel:
        linear 1.0 alpha 1.0
    parallel:
        block:
            easein_expo 0.5 ysize 230
            "images/UI/unalived_ren2.png"
            ysize 259
            easein_expo 0.5 ysize 230
            "images/UI/unalived_ren1.png"
            ysize 259
            repeat
image survivescreen_bg:
    "images/bgs/bg_mottledgrey.png"
    alpha 0.0
    linear 3.0 alpha 1.0
image deathscreen_bg2:
    "pitchblack"
    transform_anchor True
    yanchor 0
    xanchor 0
    ysize 5
    xsize 1500
    rotate 29
    xpos -1280
    ypos -720
    pause 0.5
    easein_expo 0.2 xpos 0 ypos 0 rotate 20
    easein_expo 1.0 ypos 45 ysize 400 rotate 10
image survivescreen_bg2:
    "darkgrey"
    transform_anchor True
    yanchor 0
    xanchor 0
    ysize 5
    xsize 1500
    rotate 29
    xpos -1280
    ypos -720
    pause 2.5
    easein_expo 0.2 xpos 0 ypos 0 rotate 20
    easein_expo 1.0 ypos 45 ysize 400 rotate 10
image deathscreen_splatter:
    "images/UI/deathscreen_splatter.png"
    alpha 0.0
    yanchor 0.5
    xanchor 0.5
    xalign 0.5
    yalign 0.5
    transform_anchor True
    zoom 1.5
    rotate 15
    linear 0.05 alpha 1.0 zoom 1.0 rotate 0
image deathscreen_chains:
    contains:
        "movingchains"
        transform_anchor True
        yanchor 0
        xanchor 0
        rotate 105
        zoom 0.5
        ypos 430
        xoffset -2800
        yoffset -800
        pause 1.0
        easein_expo 1.5 xoffset 0 yoffset 0
    contains:
        "movingchains"
        transform_anchor True
        yanchor 0
        xanchor 0
        rotate 285
        zoom 0.5
        ypos -50
        xoffset 2800
        yoffset 800
        pause 1.0
        easein_expo 1.5 xoffset 0 yoffset 0
image survivalchains:
    contains:
        "movingchains"
        transform_anchor True
        yanchor 0
        xanchor 0
        rotate 105
        zoom 0.5
        ypos 430
        xoffset 0
        yoffset -850
        pause 0.3
        easein 1.5 xoffset 0 yoffset 400
    contains:
        "movingchains"
        transform_anchor True
        yanchor 0
        xanchor 0
        rotate -100
        zoom 0.4
        ypos 430
        xoffset 0
        yoffset -850
        pause 0.5
        easein 1.5 xoffset 0 yoffset 800
    contains:
        "movingchains"
        transform_anchor True
        yanchor 0
        xanchor 0
        rotate -95
        zoom 0.9
        ypos 430
        xoffset 0
        yoffset -850
        easein_expo 1.5 xoffset 0 yoffset 800
    contains:
        "movingchains"
        transform_anchor True
        yanchor 0
        xanchor 0
        rotate 105
        zoom 0.3
        ypos 430
        xoffset 500
        yoffset -850
        pause 0.8
        linear 1.5 xoffset 600 yoffset 800
    contains:
        "movingchains"
        transform_anchor True
        yanchor 0
        xanchor 0
        rotate -100
        zoom 0.25
        ypos 430
        xoffset 0
        yoffset -850
        pause 0.9
        linear 1.5 xoffset 0 yoffset 800
image survival_movingchains:
    contains:
        "movingchains_white"
        transform_anchor True
        yanchor 0
        xanchor 0
        rotate 105
        zoom 0.5
        ypos 430
        xoffset -2800
        yoffset -800
        pause 1.0
        easein_expo 1.5 xoffset 0 yoffset 0
    contains:
        "movingchains_white"
        transform_anchor True
        yanchor 0
        xanchor 0
        rotate 285
        zoom 0.5
        ypos -50
        xoffset 2800
        yoffset 800
        pause 1.0
        easein_expo 1.5 xoffset 0 yoffset 0
image survival_brokenchains:
    contains:
        "images/UI/chains_broken_3.png"
        yanchor 0.5
        xanchor 0.5
        xalign 0.5
        yalign 0.5
        zoom 0.0
        pause 3.6
        easein_expo 0.1 zoom 1.0
    contains:
        "images/UI/chains_broken_1.png"
        transform_anchor True
        yanchor 1.0
        xanchor 1.0
        rotate -120
        xalign 0.5
        yalign 0.5
        zoom 0.5
        alpha 0.0
        pause 3.5
        alpha 1.0
        easein_expo 0.1 zoom 1.0 xalign 1.0 yalign 0.15 rotate 0
    contains:
        "images/UI/chains_broken_2.png"
        transform_anchor True
        yanchor 1.0
        xanchor 1.0
        rotate -120
        xalign 0.5
        yalign 0.5
        zoom 0.5
        alpha 0.0
        pause 3.5
        alpha 1.0
        easein_expo 0.1 zoom 1.0 xalign 0.0 yalign 0.85 rotate 0
image darken:
    contains:
        "pitchblack"
        alpha 0.0
        linear 0.1 alpha 0.75
    contains:
        "images/UI/greensplatter.png"
        linear 0.1 alpha 1.0
    contains:
        "movingchains"
        rotate 45
        zoom 0.5
        xpos 100
        alpha 0.0
        linear 0.1 alpha 1.0
    contains:
        "movingchains"
        rotate 225
        zoom 0.5
        xpos 420
        linear 0.1 alpha 1.0
    on hide:
        linear 0.1 alpha 0.0
image movingchains:
    contains:
        "images/UI/chains.png"
        yoffset 0
        linear 10.0 yoffset -5270
        repeat
    contains:
        "images/UI/chains.png"
        yoffset 2635
        linear 10.0 yoffset -2635
        repeat
    contains:
        "images/UI/chains.png"
        yoffset 5270
        linear 10.0 yoffset 0
        repeat
    contains:
        "images/UI/chains.png"
        yoffset -2635
        linear 10.0 yoffset -7905
        repeat
    contains:
        "images/UI/chains.png"
        yoffset 7905
        linear 10.0 yoffset 2635
        repeat
image movingchains_white:
    contains:
        "images/UI/chains_white.png"
        yoffset 0
        linear 10.0 yoffset -5270
        repeat
    contains:
        "images/UI/chains_white.png"
        yoffset 2635
        linear 10.0 yoffset -2635
        repeat
    contains:
        "images/UI/chains_white.png"
        yoffset 5270
        linear 10.0 yoffset 0
        repeat
    contains:
        "images/UI/chains_white.png"
        yoffset -2635
        linear 10.0 yoffset -7905
        repeat
    contains:
        "images/UI/chains_white.png"
        yoffset 7905
        linear 10.0 yoffset 2635
        repeat
image stillchains:
    contains:
        "images/UI/chains.png"
        yoffset 0
    contains:
        "images/UI/chains.png"
        yoffset 2635
    contains:
        "images/UI/chains.png"
        yoffset 5270
    contains:
        "images/UI/chains.png"
        yoffset -2635
    contains:
        "images/UI/chains.png"
        yoffset 7905
image effect_heartbeat:
    "images/effects/effect_heartbeat.png"
    xanchor 0.5
    yanchor 0.5
    ypos 552
    xpos 280
    alpha 0
    zoom 0.1
    easein 0.1 zoom 0.7 alpha 1.0
    easeout 0.2 zoom 1.2 alpha 0.0
image effect_heartbeat_red:
    "images/effects/effect_heartbeat_red.png"
    xanchor 0.5
    yanchor 0.5
    ypos 552
    xpos 280
    alpha 0
    zoom 0.1
    easein 0.1 zoom 0.7 alpha 1.0
    easeout 0.2 zoom 1.2 alpha 0.0
image bleedingheart:
    "images/UI/bleedingheart_0.png"
    ypos 25
    xpos 27
    xanchor 0.5
    yanchor 0.3
    zoom 0.7
    easeout 0.1 zoom 1.2
    easeout 0.05 zoom 1.0
    "images/UI/bleedingheart_1.png"
    pause 0.2
    "images/UI/bleedingheart_2.png"
    pause 0.2
    "images/UI/bleedingheart_3.png"
    pause 0.2
    block:
        "images/UI/bleedingheart_4.png"
        pause 0.15
        "images/UI/bleedingheart_45.png"
        pause 0.15
        "images/UI/bleedingheart_5.png"
        pause 0.15
        "images/UI/bleedingheart_55.png"
        pause 0.15
        "images/UI/bleedingheart_6.png"
        pause 0.15
        "images/UI/bleedingheart_65.png"
        pause 0.15
        "images/UI/bleedingheart_7.png"
        pause 0.15
        "images/UI/bleedingheart_75.png"
        pause 0.15
        "images/UI/bleedingheart_8.png"
        pause 0.15
        "images/UI/bleedingheart_85.png"
        pause 0.15
        repeat
image effect_strugglesplash:
    choice:
        "images/effects/effect_strugglesplash1.png"
    choice:
        "images/effects/effect_strugglesplash2.png"
    choice:
        "images/effects/effect_strugglesplash3.png"
    choice:
        "images/effects/effect_strugglesplash4.png"
    choice:
        "images/effects/effect_strugglesplash5.png"
    zoom 0.5
    alpha 0.7
    xalign 0.5
    yalign 0.5
    xanchor 0.5
    yanchor 0.5
    easeout_expo 0.05 alpha 1.0 zoom 1.0
    easeout 0.1 alpha 0.0 zoom 1.1
image effect_injury:
    on show:
        "images/effects/effect_HP_hit_splash.png"
        rotate -10
        zoom 0.5
        alpha 0.7
        xalign 0.0
        yalign 0.0
        xpos 160
        ypos 260
        xanchor 0.5
        yanchor 0.5
        easeout_expo 0.05 alpha 1.0 zoom 1.0
        pause 0.4
        easeout 0.5 alpha 0.0
    on replace:
        "images/effects/effect_HP_hit_splash.png"
        rotate -10
        zoom 0.5
        alpha 0.7
        xalign 0.0
        yalign 0.0
        xpos 160
        ypos 260
        xanchor 0.5
        yanchor 0.5
        easeout_expo 0.05 alpha 1.0 zoom 1.0
        pause 0.4
        easeout 0.5 alpha 0.0
image effect_sanityhit:
    on show:
        "images/effects/effect_sanity_hit_shatter.png"
        rotate -11
        zoom 0.1
        alpha 0.0
        xalign 0.0
        yalign 0.0
        xanchor 0.5
        yanchor 0.5
        xpos 90
        ypos 260
        easein_expo 0.3 alpha 0.8 zoom 1.0
        easeout 0.2 alpha 0.0 zoom 1.2
    on replace:
        "images/effects/effect_sanity_hit_shatter.png"
        rotate -11
        zoom 0.1
        alpha 0.0
        xalign 0.0
        yalign 0.0
        xanchor 0.5
        yanchor 0.5
        xpos 90
        ypos 260
        easein_expo 0.3 alpha 0.8 zoom 1.0
        easeout 0.2 alpha 0.0 zoom 1.2
image effect_injury_2:
    pause 0.1
    xalign 0
    yalign 0
    ypos 458
    xpos 155
    pause 0.3
    "images/effects/effect_HP_hit_drip_1.png"
    pause 0.07
    "images/effects/effect_HP_hit_drip_2.png"
    pause 0.07
    "images/effects/effect_HP_hit_drip_3.png"
    pause 0.07
    "images/effects/effect_HP_hit_drip_4.png"
    pause 0.09
    "images/effects/effect_HP_hit_drip_5.png"
    ypos 462
    pause 0.07
    alpha 0
image effect_sanityhit_2:
    pause 0.1
    xalign 0
    yalign 0
    ypos 469
    xpos 92
    pause 0.4
    "images/effects/effect_sanity_hit_drip_1.png"
    pause 0.07
    "images/effects/effect_sanity_hit_drip_2.png"
    pause 0.07
    "images/effects/effect_sanity_hit_drip_3.png"
    pause 0.07
    "images/effects/effect_sanity_hit_drip_4.png"
    pause 0.09
    "images/effects/effect_sanity_hit_drip_5.png"
    ypos 493
    pause 0.07
    alpha 0
image effect_bloodsplatter:
    "images/effects/effect_bloodsplatter_light.png"
    alpha 0
    zoom 0.0
    xpos 700
    ypos 850
    easein_expo 0.15 zoom 1.0 alpha 1.0
    linear 0.2 alpha 0.0
image effect_bloodsplatter_thick:
    "images/effects/effect_bloodsplatter.png"
    alpha 0
    zoom 0.0
    xpos 700
    ypos 850
    easein_expo 0.2 zoom 1.0 alpha 1.0
    linear 0.2 alpha 0.0
image HP_bar_thumb:
    "images/UI/bar_HP_thumb_1.png" with Dissolve(0.2, alpha=True)
    pause 0.3
    "images/UI/bar_HP_thumb_2.png" with Dissolve(0.2, alpha=True)
    pause 0.3
    "images/UI/bar_HP_thumb_3.png" with Dissolve(0.2, alpha=True)
    pause 0.3
    repeat
image sanity_bar_thumb:
    "images/UI/bar_sanity_thumb_1.png" with Dissolve(0.2, alpha=True)
    pause 0.3
    "images/UI/bar_sanity_thumb_2.png" with Dissolve(0.2, alpha=True)
    pause 0.3
    "images/UI/bar_sanity_thumb_3.png" with Dissolve(0.2, alpha=True)
    pause 0.3
    repeat
image green_bar_thumb:
    "images/UI/bar_green_thumb_1.png" with Dissolve(0.2, alpha=True)
    pause 0.3
    "images/UI/bar_green_thumb_2.png" with Dissolve(0.2, alpha=True)
    pause 0.3
    "images/UI/bar_green_thumb_3.png" with Dissolve(0.2, alpha=True)
    pause 0.3
    repeat
image opendrain:
    "images/UI/button_search_grate_open.png"
    xoffset -48
    yoffset -169
image openfridge:
    "images/UI/button_search_fridge_hover.png"
    xoffset 42
    yoffset 34
image opensinkcabinet:
    "images/UI/button_search_cabinet1_hover.png"
    xoffset -5
    yoffset -169
image opencabinet:
    "images/UI/button_search_cabinet2_hover.png"
    xoffset -112
    yoffset -256
image opendrawer1:
    "images/UI/button_search_drawer1_hover.png"
    xoffset -10
    yoffset -280
image opendrawer2:
    "images/UI/button_search_drawer2_hover.png"
    xoffset 83
    yoffset -282
image opendoor:
    "images/UI/button_search_door_hover.png"
    xoffset 195
    yoffset 327
image closeddoor:
    "images/UI/button_search_door_hoverclosed.png"
    xoffset 195
    yoffset 327
image renscare_idle:
    "images/sprites/ren_stairs_1.png"
image renscare_anim:
    "images/sprites/ren_stairs_1.png"
    pause 0.2
    "images/sprites/ren_stairs_2.png"
    pause 0.5
    "images/sprites/ren_stairs_3.png"
image renscare_empty:
    "images/effects/renscare_empty.png"
    xsize 343
    ysize 226
image spider_idle:
    "images/sprites/meme_spider_1.png"
image spider_anim:
    alpha 1.0
    "images/sprites/meme_spider_1.png"
    pause 0.2
    "images/sprites/meme_spider_2.png"
    pause 0.4
    "images/sprites/meme_spider_3.png"
    linear 1.0 alpha 0.0
image spider_empty:
    "images/effects/meme_spider_empty.png"
    xsize 100
    ysize 69
image strugglebutton_anim:
    "images/UI/button_bound_1.png"
    pause 0.1
    "images/UI/button_bound_2.png"
    pause 0.1
    repeat
image strugglebutton_bandage_anim:
    "images/UI/button_bandage_bound_1.png"
    pause 0.1
    "images/UI/button_bandage_bound_2.png"
    pause 0.1
    repeat
image dreamname:
    xpos 460
    ypos 565
    block:
        choice:
            "images/effects/dreamname_1.png"
        choice:
            "images/effects/dreamname_2.png"
        choice:
            "images/effects/dreamname_3.png"
        choice:
            "images/effects/dreamname_4.png"
        choice:
            "images/effects/dreamname_5.png"
        choice:
            "images/effects/dreamname_6.png"
        pause 0.1
        repeat
image attack_slash:
    "images/effects/effect_slash.png"
    xalign 0.5
    yalign 0.5
    alpha 0.0
    xoffset -300
    yoffset 100
    easeout_expo 0.1 alpha 1.0 xoffset 0 yoffset 0
    pause 0.2
    linear 0.4 alpha 0.0
image effect_bloodcough:
    "images/effects/effect_bloodcough.png"
    alpha 0
    zoom 0.5
    yanchor 0.5
    xanchor 0.5
    yoffset -410
    xoffset -290
    easein_expo 0.1 alpha 1 zoom 1
    easein 0.1 alpha 0 zoom 1.2
image camerabutton:
    "images/UI/camerabutton_grey.png"
    zoom 0.8
image camerabutton_hover:
    "images/UI/camerabutton_hover.png"
    zoom 0.8
image tinycamera:
    "images/UI/camerabutton_idle.png"
    zoom 0.5
    yoffset 6
image deathtoken_spin:
    "images/UI/deathtoken_small.png"
    xsize 32
    xanchor 0.5
    yanchor 0.5
    alpha 0.0
    easein 0.1 zoom 2.0 alpha 1.0
    easeout 0.2 zoom 1.0
    block:
        linear 0.1 xsize 2
        linear 0.1 xsize 32
        repeat
image deathtoken_get:
    pause 0.5
    contains:
        "deathtoken_spin"
        alpha 1.0
        zoom 1.0
        yoffset 0
        pause 0.3
        easeout 0.5 alpha 0.0 yoffset -50
image screenshotmissing_thumb_text = Text("Screenshot not loading properly", xalign=0.5, yalign=0.5, font="images/fonts/BravoSC.otf", size=18)
image screenshotmissing_thumb:
    contains:
        "images/UI/screenshotmissing_thumb.png"
    contains:
        "screenshotmissing_thumb_text"
image screenshotmissing_text = Text("Screenshot not loading properly:\n\n- Sometimes screenshots may have difficulty loading from the Main Menu.\nTry starting a new game or loading a save file, then checking your Photo Gallery.\n\n- If all of your screeenshots are missing, your screenshot files may have been misplaced.\nTry searching your hard drive for 'screenshot0001.png', 'screenshot0002.png', etc.\nIf you find your screenshots, place them in the game folder\nunder images/screenshots/ to repair your gallery.\n\n- After making changes, you may have to quit and relaunch your game to see the effects.", xalign=0.5, yalign=0.5)
image screenshotmissing:
    contains:
        "images/UI/screenshotmissing.png"
    contains:
        "screenshotmissing_text"
image button_struggle_right:
    "images/UI/button_struggle.png"
    rotate 90
image bar_stomp_1:
    "#000000"
image bar_stomp_2:
    "#000000"
image meme_camera:
    "images/bgs/camera.png"
    yoffset 50
image blue_dream:
    "images/UI/blue_dream_smoke_1.png"
    alpha 0.0
    linear .5 alpha 1.0
    pause 0.5
    parallel:
        linear 1.5 alpha 0.0
    parallel:
        "images/UI/blue_dream_smoke_2.png" with Dissolve(0.05)
        pause 0.1
        "images/UI/blue_dream_smoke_3.png" with Dissolve(0.05)
        pause 0.1
        "images/UI/blue_dream_smoke_4.png" with Dissolve(0.05)
        pause 0.1
        "images/UI/blue_dream_smoke_5.png" with Dissolve(0.05)
        pause 0.1
        "images/UI/blue_dream_smoke_6.png" with Dissolve(0.05)
        pause 0.1
        "images/UI/blue_dream_smoke_7.png" with Dissolve(0.05)
        pause 0.1
        "images/UI/blue_dream_smoke_8.png" with Dissolve(0.05)
        pause 0.1
        "images/UI/blue_dream_smoke_9.png" with Dissolve(0.05)
        pause 0.1
        "images/UI/blue_dream_smoke_10.png" with Dissolve(0.05)
        pause 0.1
        "images/UI/blue_dream_smoke_11.png" with Dissolve(0.05)
        pause 0.1
        "images/UI/blue_dream_smoke_12.png" with Dissolve(0.05)
        pause 0.1
        "images/UI/blue_dream_smoke_13.png" with Dissolve(0.05)
        pause 0.1
        alpha 0.0

transform sw_title:
    xalign 0.5
    yalign 0
    yoffset 25
transform sw_text:
    xalign 0.5
    yalign 0
    yoffset 190
transform sw_button1:
    xalign 0.5
    yalign 1.0
    xanchor 1.0
    xoffset -50
    yoffset -125
transform sw_button2:
    xalign 0.5
    yalign 1.0
    xanchor 0.0
    xoffset 50
    yoffset -125
transform bar_stomp_1_transform:
    transform_anchor True
    yalign 1.0
    xalign 0.0
    xanchor 1.0
    yanchor 0.0
    yoffset 0
    xoffset 350
    on show:
        easein 0.1 rotate 85
    on hide:
        easeout 0.1 rotate -85
    on replace:
        easein 0.1 rotate 120 xoffset 100 yoffset 100
transform bar_stomp_2_transform:
    transform_anchor True
    yalign 1.0
    xalign 1.0
    xanchor 0.0
    yanchor 0.0
    yoffset 0
    xoffset -350
    on show:
        easein 0.1 rotate -60
    on hide:
        easeout 0.1 rotate 60
    on replace:
        easein 0.1 rotate -105 yoffset 100 xoffset 0
transform bar_ambush_1_transform:
    transform_anchor True
    yalign 1.0
    xalign 0.0
    xanchor 1.0
    yanchor 0.0
    yoffset 0
    xoffset -100
    on show:
        easein 0.1 rotate 115
    on hide:
        easeout 0.1 rotate -115
    on replace:
        easein 0.1 rotate 120 xoffset 100 yoffset 100
transform bar_ambush_2_transform:
    transform_anchor True
    yalign 1.0
    xalign 1.0
    xanchor 0.0
    yanchor 0.0
    yoffset 0
    xoffset -350
    on show:
        easein 0.1 rotate -50
    on hide:
        easeout 0.1 rotate 50
    on replace:
        easein 0.1 rotate -105 yoffset 100 xoffset 0
transform bar_axe_1_transform:
    transform_anchor True
    yalign 1.0
    xalign 0.0
    xanchor 1.0
    yanchor 0.0
    yoffset -100
    xoffset -100
    on show:
        easein 0.1 rotate 135
    on hide:
        easeout 0.1 rotate -135
transform bar_axe_2_transform:
    transform_anchor True
    yalign 1.0
    xalign 1.0
    xanchor 0.0
    yanchor 0.0
    yoffset 0
    xoffset 300
    on show:
        easein 0.1 rotate -135
    on hide:
        easeout 0.1 rotate 135
transform bar_combustion_1_transform:
    transform_anchor True
    yalign 0.0
    xalign 0.0
    xanchor 0.0
    yanchor 1.0
    yoffset 0
    xoffset 0
    on show:
        easein 0.1 rotate 5
    on hide:
        easeout 0.1 rotate -5
transform bar_combustion_2_transform:
    transform_anchor True
    yalign 1.0
    xalign 1.0
    xanchor 1.0
    yanchor 0.0
    yoffset 0
    xoffset 0
    on show:
        easein 0.1 rotate 5
    on hide:
        easeout 0.1 rotate -5
transform bar_renfight_1_transform:
    transform_anchor True
    yalign 1.0
    xalign 0.0
    xanchor 1.0
    yanchor 0.0
    yoffset 50
    xoffset -50
    on show:
        easein 0.1 rotate 115
    on hide:
        easeout 0.1 xoffset 0 rotate -115
transform bar_renfight_2_transform:
    transform_anchor True
    yalign 1.0
    xalign 1.0
    xanchor 0.0
    yanchor 0.0
    yoffset 0
    xoffset -300
    on show:
        easein 0.1 rotate -50
    on hide:
        easeout 0.1 xoffset 0 rotate 50
transform bar_renfight2_1_transform:
    transform_anchor True
    yalign 1.0
    xalign 0.0
    xanchor 1.0
    yanchor 0.0
    yoffset 0
    xoffset 270
    on show:
        easein 0.1 rotate 75
    on hide:
        easeout 0.1 xoffset 0 rotate -75
transform bar_renfight2_2_transform:
    transform_anchor True
    yalign 1.0
    xalign 1.0
    xanchor 0.0
    yanchor 0.0
    yoffset 0
    xoffset -200
    on show:
        easein 0.1 rotate -80
    on hide:
        easeout 0.1 xoffset 0 rotate 80
transform bar_renattack_1_transform:
    transform_anchor True
    yalign 1.0
    xalign 0.0
    xanchor 1.0
    yanchor 0.0
    yoffset -400
    xoffset -50
    on show:
        easein 0.1 rotate 155
    on hide:
        easeout 0.1 xoffset 0 rotate -155
transform bar_renattack_2_transform:
    transform_anchor True
    yalign 1.0
    xalign 1.0
    xanchor 0.0
    yanchor 0.0
    yoffset 0
    xoffset -250
    on show:
        easein 0.1 rotate -40
    on hide:
        easeout 0.1 xoffset 0 rotate 40
transform bar_food_1_transform:
    transform_anchor True
    yalign 1.0
    xalign 0.0
    xanchor 1.0
    yanchor 0.0
    yoffset -350
    xoffset -50
    on show:
        easein 0.1 rotate 135
    on hide:
        easeout 0.1 yoffset 150 xoffset 0 rotate -90
transform bar_food_2_transform:
    transform_anchor True
    yalign 1.0
    xalign 1.0
    xanchor 0.0
    yanchor 0.0
    yoffset 0
    xoffset -200
    on show:
        easein 0.1 rotate -73
    on hide:
        easeout 0.1 xoffset 0 rotate 73
transform bar_drain_1_transform:
    transform_anchor True
    yalign 1.0
    xalign 0.0
    xanchor 1.0
    yanchor 0.0
    yoffset 0
    xoffset 290
    on show:
        easein 0.1 rotate 55
    on hide:
        easeout 0.1 xoffset 0 rotate -55
transform bar_drain_2_transform:
    transform_anchor True
    yalign 0.0
    xalign 1.0
    xanchor 0.0
    yanchor 1.0
    yoffset 280
    xoffset 0
    on show:
        easein 0.1 rotate -50
    on hide:
        easeout 0.1 xoffset 0 rotate 50
transform bar_bj_1_transform:
    transform_anchor True
    yalign 1.0
    xalign 0.0
    xanchor 1.0
    yanchor 0.0
    yoffset 100
    xoffset 0
    on show:
        easein 0.1 xoffset 400 rotate 75
    on hide:
        easeout 0.1 xoffset 0 rotate -75
transform bar_bj_2_transform:
    transform_anchor True
    yalign 1.0
    xalign 1.0
    xanchor 0.0
    yanchor 0.0
    yoffset 0
    xoffset 0
    on show:
        easein 0.1 xoffset -400 rotate -60
    on hide:
        easeout 0.1 xoffset 0 rotate 60
transform change_transform(old, new):
    contains:
        old
        yalign 1.0
        xalign 1.0
        alpha 1.0
        xoffset 0
        easein 0.05 alpha 0.0 xoffset 20
    contains:
        new
        yalign 1.0
        xalign 1.0
        alpha 0.0
        xoffset 20
        easeout 0.05 alpha 1.0 xoffset 0
define config.side_image_change_transform = change_transform
transform navigation_tilter:
    rotate 20
    xanchor 0
    yanchor 0
    xoffset 870
    yoffset -140
    pause 2.0
    block:
        easein_expo 1.0 xoffset 880
        pause 0.5
        easeout_expo 1.0 xoffset 875
        easein_expo 1.0 xoffset 870
        pause 0.5
        easeout_expo 1.0 xoffset 875
        repeat
transform navsexy1:
    alpha 0.0
    xoffset 10
    easein 0.25 alpha 1.0 xoffset 0
transform navsexy2:
    alpha 0.0
    xoffset 10
    time 0.1
    easein 0.25 alpha 1.0 xoffset 0
transform navsexy3:
    alpha 0.0
    xoffset 10
    time 0.2
    easein 0.25 alpha 1.0 xoffset 0
transform navsexy4:
    alpha 0.0
    xoffset 10
    time 0.3
    easein 0.25 alpha 1.0 xoffset 0
transform navsexy5:
    alpha 0.0
    xoffset 10
    time 0.4
    easein 0.25 alpha 1.0 xoffset 0
transform navsexy6:
    alpha 0.0
    xoffset 10
    time 0.5
    easein 0.25 alpha 1.0 xoffset 0
transform navsexy7:
    alpha 0.0
    xoffset 10
    time 0.6
    easein 0.25 alpha 1.0 xoffset 0
transform navunsexy1:
    time 0.6
    easein 1.5 alpha 0.0
transform navunsexy2:
    time 0.5
    easein 0.1 xoffset 25 alpha 0.0
transform navunsexy3:
    time 0.4
    easein 0.1 xoffset 25 alpha 0.0
transform navunsexy4:
    time 0.3
    easein 0.1 xoffset 25 alpha 0.0
transform navunsexy5:
    time 0.2
    easein 0.1 xoffset 25 alpha 0.0
transform navunsexy6:
    time 0.1
    easein 0.1 xoffset 25 alpha 0.0
transform navunsexy7:
    easein 0.1 xoffset 25 alpha 0.0
transform menuhider:
    on hide:
        linear 0.1 yoffset -20 alpha 0.0
transform menuitemtransform(menuitempause, menuitemoffset):
    xoffset menuitemoffset
    alpha 0
    pause menuitempause
    easein 0.1 xoffset 0 alpha 1.0
transform confirmtilter:
    transform_anchor True
    xanchor 0.5
    yanchor 0.5
    rotate -2
    on show:
        alpha 0.0
        zoom 0.9
        easeout 0.08 alpha 1.0 zoom 1.1
        easein 0.02 zoom 1.0
    on hide:
        easein 0.02 zoom 1.1
        easeout 0.08 alpha 0.0 zoom 0.9
transform chainsholder1:
    zoom 0.08
    rotate 35
    ypos 500
    xpos 1200
transform chainsholder2:
    zoom 0.08
    rotate 50
    ypos 540
    xpos 1320
transform dialogue_button_back_transform:
    transform_anchor True
    xanchor 0.5
    yanchor 0.5
    rotate 22
    ypos 543
    xpos 107
    zoom 1
    on hover:
        easeout 0.03 xoffset -5 yoffset -3 zoom 1.03
    on idle:
        easein 0.1 xoffset 0 yoffset 0 zoom 1
transform dialogue_button_skip_transform:
    transform_anchor True
    xanchor 0.5
    yanchor 0.5
    rotate 21
    ypos 587
    xpos 210
    zoom 1
    on hover:
        easeout 0.03 xoffset 5 yoffset 2 zoom 0.97
    on idle:
        easein 0.1 xoffset 0 yoffset 0 zoom 1
transform dialogue_button_save_transform:
    transform_anchor True
    xanchor 0.5
    yanchor 0.5
    rotate 14
    ypos 630
    xpos 182
    zoom 1
    on hover:
        easeout 0.03 xoffset 5 yoffset 1 zoom 0.97
    on idle:
        easein 0.1 xoffset 0 yoffset 0 zoom 1
transform choice_button_save_transform:
    transform_anchor True
    xanchor 0.5
    yanchor 0.5
    rotate -18
    zoom 1
    on appear:
        xoffset -130
        easeout 0.1 xoffset 0
    on hover:
        easeout 0.03 xoffset -5 yoffset -1 zoom 0.97
    on idle:
        easein 0.1 xoffset 0 yoffset 0 zoom 1
transform menu_savebuttonshower:
    ypos 820
    xpos 264
    on show:
        xoffset -130
        easeout 0.1 xoffset 0
transform dialogue_button_load_transform:
    transform_anchor True
    xanchor 0.5
    yanchor 0.5
    rotate 14
    ypos 603
    xpos 79
    zoom 1
    on hover:
        easeout 0.03 xoffset -5 yoffset -2 zoom 1.03
    on idle:
        easein 0.1 xoffset 0 yoffset 0 zoom 1
transform dialogue_button_menu_transform:
    transform_anchor True
    xanchor 0.5
    yanchor 0.5
    rotate 5
    ypos 674
    xpos 85
    zoom 1
    on hover:
        easeout 0.03 xoffset -5 yoffset -1 zoom 1.03
    on idle:
        easein 0.1 xoffset 0 yoffset 0 zoom 1
transform dialogue_button_hide_transform:
    transform_anchor True
    xanchor 0.5
    yanchor 0.5
    rotate 6
    ypos 688
    xpos 200
    zoom 1
    on hover:
        easeout 0.03 xoffset 5 yoffset 0 zoom 0.97
    on idle:
        easein 0.1 xoffset 0 yoffset 0 zoom 1
transform barjiggler:
    rotate -10
    transform_anchor True
    xanchor 0.5
    yanchor 0.5
    zoom 0.95
    ypos 515
    xpos 200
    on replace:
        xoffset -2
        yoffset -1
        pause 0.05
        xoffset 3
        yoffset 2
        pause 0.05
        xoffset -2
        yoffset -2
        pause 0.05
        xoffset 1
        yoffset 1
    on hide:
        pause 0.1
        easeout 0.25 xoffset 10
        easein 0.25 xoffset -250
    on show:
        xoffset -250
        easein 0.25 xoffset 10
        easeout 0.25 xoffset -0
transform barjiggler2:
    rotate -11
    transform_anchor True
    xanchor 0.5
    yanchor 0.5
    zoom 0.95
    ypos 525
    xpos 150
    on replace:
        xoffset -2
        yoffset -1
        pause 0.05
        xoffset 3
        yoffset 2
        pause 0.05
        xoffset -2
        yoffset -2
        pause 0.05
        xoffset 1
        yoffset 1
    on hide:
        easeout 0.25 xoffset 10
        easein 0.25 xoffset -250
    on show:
        xoffset -250
        pause 0.1
        easein 0.25 xoffset 10
        easeout 0.25 xoffset -0
transform redjiggler:
    xoffset -2
    yoffset -1
    pause 0.05
    xoffset 3
    yoffset 2
    pause 0.05
    xoffset -2
    yoffset -2
    pause 0.05
    xoffset 1
    yoffset 1
transform dialogue_pos:
    rotate -1
    transform_anchor True
transform who_pos:
    rotate -9
    yoffset 6
    xoffset -5
transform who_pos_mc:
    rotate 6
    yoffset 5
    xoffset -5
transform heartmeter_temp_transform:
    xanchor 0
    yanchor 20
    transform_anchor True
    on show:
        zoom 0.5
        alpha 0.0
        easein 0.1 zoom 1.0 alpha 1.0
    on hide:
        easein 0.1 zoom 0.5 alpha 0.0
transform tutorial_popup:
    xanchor 0.0
    yanchor 0.0
    transform_anchor True
    rotate -2
    on show:
        alpha 0.0
        zoom 0.9
        easein 0.1 alpha 1.0 zoom 1.1
        easeout 0.05 zoom 1.0
    on hide:
        easeout 0.05 zoom 1.1
        easein 0.1 alpha 0.0 zoom 0.9
transform choosenametransform:
    on show:
        xoffset 500
        yoffset 720
        easein 0.5 xoffset 0 yoffset 0
    on hide:
        easeout 0.25 xoffset -1280
transform leaveright:
    on hide:
        alpha 1.0
        easein 0.1 xoffset 20 alpha 0.0
transform leaveleft:
    on hide:
        alpha 1.0
        easein 0.1 xoffset -20 alpha 0.0
transform enterright:
    alpha 0.0
    xoffset 20
    yalign 1.0
    xalign 0.5
    easeout 0.2 xoffset 0 alpha 1.0
transform enterleft:
    alpha 0.0
    xoffset -20
    yalign 1.0
    xalign 0.5
    easeout 0.2 xoffset 0 alpha 1.0
transform struggletransform:
    xanchor 0.5
    yanchor 0.5
    yalign 0.55
    on show:
        alpha 0.0
        zoom 0.8
        easeout 0.1 alpha 1.0 zoom 1.1
        easein 0.05 zoom 1.0
    on hide:
        easein 0.05 zoom 1.1
        easeout 0.1 alpha 0.0 zoom 0.8
transform strugglebartransform:
    xanchor 0.5
    yanchor 0.5
    xalign 0.5
    linear 0.05 zoom 1.05
    linear 0.3 zoom 0.95
    repeat
transform deathtitle:
    xanchor 0.5
    yanchor 0.5
    xalign 0.5
    yalign 0.5
    yoffset -40
    rotate 10
    zoom 2.0
    alpha 0.0
    easein_expo 0.2 alpha 1.0 zoom 1.0
    block:
        parallel:
            easein 1 zoom 1.05
            easeout 1 zoom 0.95
            repeat
        parallel:
            linear 2.0 rotate 12
            linear 2.0 rotate 8
            repeat
transform deathbuttons:
    xalign 0.5
    rotate 10
    yoffset 260
    xoffset -35
    alpha 0.0
    easein 1.0 alpha 1.0
transform restbutton_transform:
    on show:
        yoffset 100
        easein 0.2 yoffset 0
    on hide:
        easein 0.2 yoffset 100
transform knifeattackbutton_transform:
    zoom 0.7
    on show:
        yoffset -170
        easein 0.2 yoffset 0
    on hide:
        easein 0.2 yoffset -170
transform knifeattackbutton_transform_side:
    zoom 0.8
    on show:
        xoffset 170
        easein 0.2 xoffset 0
    on hide:
        easein 0.2 xoffset 170
transform strugglebutton_transform:
    on show:
        yoffset -170
        easein 0.2 yoffset 0
    on hide:
        easein 0.2 yoffset -170
transform strugglebutton_anim_transform:
    on show:
        xoffset -4
        yoffset -2
        pause 0.05
        xoffset 6
        yoffset 4
        pause 0.05
        xoffset -4
        yoffset -4
        pause 0.05
        xoffset 2
        yoffset 2
transform laugh:
    yoffset 0
    easein .05 yoffset 15
    easeout .1 yoffset 0
    easein .05 yoffset 10
    easeout .1 yoffset 5
    yoffset 0
transform pulse:
    xanchor 0.5
    yanchor 0.5
    xalign 0.5
    yalign 0.5
    linear 0.1 zoom 1.02
    linear 0.05 zoom 1.01
    linear 0.05 zoom 1.02
    linear 0.05 zoom 1.01
    pause 0.8
    linear 0.1 zoom 1.0
    pause 0.2
    repeat
transform spriteshake:
    xoffset 2
    pause 0.02
    yoffset -2
    pause 0.02
    xoffset -1
    pause 0.02
    yoffset 1
    pause 0.02
    xoffset 1
    pause 0.02
    yoffset -1
    pause 0.02
    xoffset -2
    pause 0.02
    yoffset 2
    repeat
transform fittogallery:
    xsize 1280
    ysize 720
transform rotatemusiclabel:
    rotate 90

label splashscreen:
    scene pitchblack
    show splash_static:
        alpha 0
        xalign 0
        yalign 0
        linear 0.5 alpha 1.0
    $ renpy.pause(0.5,hard=True)
    show splash_diamond:
        alpha 0
        xalign 0
        yalign 0
        linear 0.5 alpha 1.0
    show splash_glow:
        alpha 0
        xalign 0.5
        yalign 0.5
        zoom 0.1
        easein 0.5 zoom 1.0
    show splash_swirl:
        transform_anchor True
        yanchor 0.5
        xanchor 0.5
        yalign 0.5
        xalign 0.5
        rotate -20
        alpha 0
        zoom 0.8
        easein_expo 0.5 rotate 0 alpha 1.0 zoom 1.0
    $ renpy.pause(0.5,hard=True)
    show splash_logoskin:
        alpha 0
        xalign 0
        yalign 0
        linear 0.5 alpha 1.0
    $ renpy.pause(0.5,hard=True)
    hide splash_static
    hide splash_glow
    hide splash_swirl
    show pitchblack behind splash_logoskin
    play sound [ "<silence .5>", "audio/sfx_knife_stab.ogg" ]
    show splash_logoknife behind splash_logoskin:
        yalign 0.5
        xalign 0.5
        xoffset 400
        yoffset -250
        easeout_expo 0.5 xoffset -10 yoffset 10
        easein 0.1 xoffset 0 yoffset 0
    show splash_diamond:
        easeout_expo 0.5 xoffset -5 yoffset 5
        easein 0.1 xoffset 0 yoffset 0
    show splash_logoskin:
        easeout_expo 0.5 xoffset -5 yoffset 5
        easein 0.1 xoffset 0 yoffset 0
    show splash_DMG
    $ renpy.pause(2.0,hard=True)
    hide splash_logoknife
    hide splash_diamond
    hide splash_logoskin
    hide splash_DMG
    with quickdissolve
    scene pitchblack
    call screen splash_warnings
    $ renpy.pause(hard=True)
    label keepgoing:
    pause 0.5
    play music "audio/music_mainmenu.ogg"
    if persistent.achievementnumber >= 28:
        show startmenu_cutout_bloody_startup:
            yalign 0.0
    else:
        show startmenu_cutout_startup:
            yalign 0.0
    show startmenu_titlefade
    pause 1.4
    show startmenu_titleflash
    if len(persistent.endings) >= 21:
        show reward_diamond at reward_diamond_location
    if persistent.achievementnumber >= 28:
        show startmenu_knifegreen_flash behind startmenu_cutout_bloody_startup
    else:
        show startmenu_knifegreen_flash behind startmenu_cutout_startup
    pause 1.0
    show startmenu_basetexture_singleburn behind startmenu_knifegreen_flash
    show startmenu_basetexture_doubleburn behind startmenu_knifegreen_flash
    pause 1.45
    return

label start:
    default g_who = " "
    default meme = False
    default sexcontent = 1
    default sex = False
    default sexcg = False
    default statbars = False
    default deathmessage = ""
    default player_name = ""
    default strade_name = "Stranger"
    default ren_name = "???"
    default dream_name = " "
    default strade_love = 0
    default ren_love = 0
    default stat_love = 0
    default sanity = 100
    default health = 100
    default stat_health = 0
    default stat_sanity = 0
    default store_health = 0
    default store_sanity = 0
    default joker = 0
    default talker = 0
    default fighter = 0
    default lover = 0
    default crier = 0
    default joker_surprise = False
    default talker_surprise = False
    default fighter_surprise = False
    default fighter_surprise_positive = True
    default fighter_surprise_ren = False
    default lover_surprise = False
    default lover_surprise_positive = True
    default crier_surprise = False
    default crier_surprise_positive = True
    default spare_surprise = False
    default keep_surprise_1 = ""
    default keep_surprise_2 = ""
    default keep_surprise_storage = ""
    default bound = True
    default waitinglie = False
    default lie2 = False
    default lie3 = False
    default drinksoda = False
    default drink1 = False
    default drink2 = False
    default drunk = False
    default needlephobia = False
    default liebchen = True
    default nightsearch_food = True
    default nightsearch_weapon = True
    default nightsearch_cabinet_1 = True
    default nightsearch_cabinet_2 = True
    default nightsearch_cabinet_3 = True
    default nightsearch_door = True
    default nightsearch_grate = True
    default nightsearch_stairs = True
    default knife = False
    default brokenleg = False
    default lockdiscovered = False
    default latchdiscovered = False
    default renreturn = False
    default rennoncon = False
    default day1throat = False
    default night1fed = False
    default day2bar = False
    default hammerdrillexp = 1
    default hammerdrillside = 1
    default day2choice = "both"
    default rengrate = False
    default unhiddenties = False
    default hiddenties = False
    default hiddenknife = False
    default painkiller = 0
    default night3_doorlock = False
    default sandwich = True
    default sandwich_fridge = False
    default dreaming = "box"
    default greenbars = False
    default night1yelled = False
    default interrogate = False
    default tablekeys = False
    default specialcombustion = False
    default rengrudge = False
    default domtrait = ""
    default chainremover = False
    default struggleminute = False
    default spiderscare = False
    default cameratime = False
    default takeknife = False
    default conceptart = ["concept_sketches_1","concept_sketches_2","concept_sketches_7","concept_sketches_3","concept_sketches_6","concept_sketches_4","concept_sketches_5","concept_uglystrade","concept_earlyver","concept_sketches_9","concept_sketches_10","concept_sketches_11","concept_nasty","concept_bg_1","concept_bg_2","concept_bg_3","concept_bg_4","concept_thepleasure","concept_sketches_8","concept_tinr","concept_standees","concept_clean"]

    show pitchblack
    if persistent.achievementnumber >= 28:
        show startmenu_puddle_static:
            easeout_expo 2 yoffset -45 xoffset -25 alpha 0
    show startmenu_basetexture:
        yalign 0
    show startmenu_knifegreen:
        yalign 0
    if persistent.achievementnumber >= 28:
        show startmenu_cutout_bloody:
            yalign 0
    else:
        show startmenu_cutout:
            yalign 0
    show startmenu_statictitle
    if len(persistent.endings) >= 21:
        show reward_diamond at reward_diamond_location
    show screen mainmenu_navigation_transition
    play music submenu fadeout 0.5 fadein 0.5
    pause 1.5
    show startmenu_basetexture:
        yalign 0
        parallel:
            easeout_expo 2 yoffset -924 xoffset -500
        parallel:
            linear 1.5 alpha 0.0
    show startmenu_knifegreen:
        yalign 0
        parallel:
            easeout_expo 2 yoffset -924 xoffset -500
        parallel:
            pause 1.0
            linear 1.0 alpha 0.0
    if persistent.achievementnumber >= 28:
        show startmenu_cutout_bloody:
            yalign 0
            easeout_expo 2 yoffset -924 xoffset -500
    else:
        show startmenu_cutout:
            yalign 0
            easeout_expo 2 yoffset -924 xoffset -500
    show startmenu_statictitle:
        easeout_expo 2 yoffset -2000 xoffset -1200
    if len(persistent.endings) >= 21:
        show reward_diamond at reward_diamond_location:
            easeout_expo 2 yoffset -2000 xoffset -1200
    show movingchains behind startmenu_statictitle:
        rotate 100
        zoom 0.5
        yoffset 750
        pause 0.5
        easeout 1 yoffset -250
    show movingchains as movingchains2 behind startmenu_statictitle:
        rotate 75
        zoom 0.5
        yoffset 900
        easeout 1.5 yoffset -350
    pause 1.0
    hide screen mainmenu_navigation_transition
    show screen gameframe
    scene pitchblack with dissolve
    call screen choosename
    $ player_name = player_name.strip()
    if player_name == "" or player_name == "choice":
        $ player_name="Buddy"
    call screen startgame with PushMove(0.2, "pushleft")
    stop music fadeout 0.5
    play ambient rain volume 0.5 fadein 1.0 fadeout 1.0
    show rain:
        alpha 0
        yalign 0
        xalign 0.5
        easein 2.0 alpha 1.0
    pause 2.0
    show rain:
        easeout 3.0 yalign 1.0
    show screen heartmeter
    $ save_name = "Intro - " + player_name
    if meme == True and achievement.has("ach_memelord") != True:
        $ persistent.ach_memelord = True
        $ achievement.grant("ach_memelord")
        $ renpy.notify("{image=diamond} Achievement Unlocked: MEMELORD")
        init:
            $ achievement.register("ach_memelord")
            $ achievement.sync()
            $ renpy.save_persistent()
            if persistent.ach_memelord == True and achievement.has("ach_memelord") != True:
                $ achievement.grant("ach_memelord")
                $ achievement.register("ach_memelord")
                $ achievement.sync()
    "The torrential downpour seemed to come out of nowhere."
    "It wasn't even cloudy when I left..."
    "I stood under an awning and watched the wall of grey solidify with a sigh."
    "My attention was coaxed to a warm yellow light coming from behind me."
    "Some kind of pub?"
    "I'd never seen it before, yet somehow it felt... nostalgic."
    "I gave up on the idea of getting home soon and opened the door."
    play ambient rain volume 0.02
    play music barmusic fadein 1.0
    scene bg_bar
    show women
    show man
    show bartender
    with dissolve
    if not persistent.tutorialid3:
        if renpy.variant("small"):
            $ renpy.show_screen('tutorial',message="You can {color=33cc00}long press{/color} the SAVE or LOAD buttons\nto instantly create or load a {color=33cc00}quicksave{/color}.",xplacement=175,yplacement=400,tutorialid="tutorialid3")
        else:
            $ renpy.show_screen('tutorial',message="You can {color=33cc00}right click{/color} the SAVE or LOAD buttons\nto instantly create or load a {color=33cc00}quicksave{/color}.",xplacement=175,yplacement=400,tutorialid="tutorialid3")
    "The sound of relaxed chatting and clinking glasses drew me in."
    "I sat down at a small table and breathed in the scent of cheap liquor and damp wood."
    play sound "audio/sfx_mug.ogg"
    show tableshadow
    show strade intro sil:
        xalign 0.5
        yalign 1.0
        yoffset -90
    show emptybeer:
        xalign 0.5
        yalign 1.0
        yoffset -92
        xoffset -240
    with quickdissolve
    pause 0.25
    s "Well, I've never seen {i}you{/i} before!"
    show strade intro with dissolve
    if not persistent.tutorialid5:
        if renpy.variant("small"):
            $ renpy.show_screen('tutorial',message="You can take a screenshot and save it to your Photo Gallery\nby using the {color=33cc00}Camera Button{/color} ({image=tinycamera}).\n{color=33cc00}Tapping{/color} the button will take a picture without the menus,\nWhile a {color=33cc00}long press{/color} will include the menus in the picture.",xplacement=700,yplacement=350,tutorialid="tutorialid5")
        else:
            $ renpy.show_screen('tutorial',message="You can take a screenshot and save it to your Photo Gallery\nby using the {color=33cc00}Camera Button{/color} ({image=tinycamera}).\n{color=33cc00}Clicking{/color} the button will take a picture without the menus,\nWhile {color=33cc00}right clicking{/color} will include the menus in the picture.",xplacement=700,yplacement=350,tutorialid="tutorialid5")
    "My attention snapped up to a man sitting at my table across from me."
    p "Uh-"
    s intro question "Are you waiting for someone?"
    menu:
        "( Lie ) \"Yeah, they should be here soon.\"":
            $ fighter += 1
            $ lover -= 1
            $ waitinglie = True
            s intro surprised "Oh? Is that so?"
            s intro knowing "Well, I'll just have to keep you company while you wait, then!"
            "I shifted in my seat."
            "I guess I'm not getting rid of this guy that easily..."
        "\"No, I just came in to escape that rain.\"":

            $ joker -= 1
            $ fighter -= 1
            show strade intro
            "He looked behind me, seemingly noticing the rain for the first time."
            s intro surprised "Wow!"
            s intro "It really is coming down, eh?"
        "\"Um... do I know you?\"":

            $ talker -= 1
            s "Well, not yet!"
            show strade intro laughing
            "He laughed, and I couldn't help but relax."
        "( Flirt ) \"Yeah, I think I was waiting for you!\"":

            $ lover += 1
            $ joker += 1
            s intro surprised "Oh ~ho!?"
            $ stat_love += 7
            s intro adoring "You're so charming!"
        "I have a tracking device up my ass." if meme:
            s intro knowing "What?"
            p "I have a functioning and broadcasting tracking device way up my ass."
            p "Just in case I get kidnapped."
            s intro suspicious "..."
            s intro gettingup "Aight. I'mma head out." with quickdissolve
            hide strade with quickdissolve
            "I watched the man leave."
            p "..."
            "I smacked my lips and kicked my feet under the table a little."
            p "This is a nice pub."
            p "Maybe I should order something."
            stop ambient fadeout 0.5
            stop music fadeout 0.5
            scene white with dissolve
            play music survivalclean
            $ deathmessage = "You had a nice night by yourself"
            jump survive

    s intro "Ah, I got a bit ahead of myself."
    $ strade_name = "Strade"
    s "My name is Strade!"
    s "What about you?"
    menu:
        "\"Oh, I'm [player_name].\"":
            $ fighter -= 1
        "\"... [player_name].\"":

            $ talker -= 1
        "\"I'm [player_name], it's nice to meet you!\"":

            $ fighter -= 1
            $ lover += 1

    if player_name.lower() == "ren":
        s intro surprised "Ren?"
        p "Is that weird or something?"
        s intro knowing "Oh, no! I just like that name."
        s intro adoring "I love it, really."
    elif player_name.lower() == "strade":
        s intro laughing "Hahaha!"
        s "REALLY!?"
        s intro question "I've never met anyone else with my name before!"
        s intro knowing "Maybe we were destined to meet."
    elif player_name.lower() == "lawrence":
        s intro question "Is that so?"
        p "Is there... something weird about it?"
        s intro "No, I like it."
        s intro adoring "It sounds mysterious!"
    else:
        pass
    s "Ah~"
    $ stat_love += 7
    s intro knowing "I'm glad you came in here."
    s intro "I was just thinking to myself how I wanted someone to talk to!"
    "I noticed that he had a light European accent of some kind."

    s "Please, let me get you a beer!"
    "He shifted in his chair, seeming as if he wasn't going to wait for an answer."
    menu:
        "\"No thanks.\"":
            $ joker -= 1
        "\"Oh, uh... I'm good, actually.\"":

            $ fighter -= 1
        "\"Really? Thanks!\"":

            $ talker += 1
            $ drink1 = True
            $ stat_love += 5
        "\"Could I have a soda instead?\"":

            $ talker += 1
            $ drinksoda = True
            s "{nw}"
            $ stat_love += 5
            s "Of course!"
        "Say nothing":

            $ talker -= 1
            $ drink1 = True

    if not drink1 and not drinksoda:
        s intro question "No?"
        s intro knowing "Okay, I'll just get one for myself then."
    show strade intro gettingup with quickdissolve
    "He grinned as he got up."
    hide strade
    hide tableshadow
    show bartender strade
    with quickdissolve
    "I watched as he sauntered towards the bar."
    "I let out a short sigh, and took a look back at the windows."
    "Still raining. Maybe even worse than before."
    "My mind wandered."
    "{i}What am I doing here?{/i}"
    show strade intro gettingup behind emptybeer:
        xalign 0.5
        yalign 1.0
        yoffset -90
    show bartender
    show tableshadow behind strade
    with quickdissolve
    "Suddenly, Strade was back."
    if drink1 or drinksoda:
        play sound "audio/sfx_mug.ogg" volume 0.5
        show stradebeer:
            xalign 0.5
            yalign 1.0
            yoffset -100
            xoffset 200
        with quickdissolve
        if drinksoda:
            if achievement.has("ach_soda") != True:
                $ persistent.ach_soda = True
                $ achievement.grant("ach_soda")
                $ renpy.notify("{image=diamond} Achievement Unlocked: SODA")
                init:
                    $ achievement.register("ach_soda")
                    $ achievement.sync()
                    $ renpy.save_persistent()
                    if persistent.ach_soda == True and achievement.has("ach_soda") != True:
                        $ achievement.grant("ach_soda")
                        $ achievement.register("ach_soda")
                        $ achievement.sync()
            show mcsoda one:
                xalign 0.5
                yalign 1.0
            with quickdissolve
        else:
            show mcbeer one:
                xalign 0.5
                yalign 1.0
            with quickdissolve
        "He set the two drinks on the table as he sat down."
    else:
        play sound "audio/sfx_mug.ogg" volume 0.5
        show stradebeer:
            xalign 0.5
            yalign 1.0
            yoffset -100
            xoffset 50
        with quickdissolve
        "He set his beer down on the table as he sat down."
    s intro "This is my favourite bar!" with quickdissolve
    s intro question "It's a good place for conversation, don't you think?"
    show strade intro
    "I looked around at the patrons, nearly all sipping beverages."
    "He was right. Everyone was talking."
    "Among the murmurs, a few excited exclamations about the weather."
    if drink1:
        "I took a sip of my beer, and he did the same."
    else:
        "He took a swig of his beer."
    s "Since I've never seen you in here before, I assume you weren't on your way to the bar."
    s intro question "Did you come from work?"
    menu:
        "\"Yeah.\"":
            $ joker -= 1
            s intro "Ah. You must be tired then."
            s intro concerned "And I'm sure you just wanted to get home too..."
            s intro sad "What terrible luck!"
        "\"I was heading back from the university, actually.\"":

            $ talker += 1
            s intro surprised "University, eh?"
            s intro "You must be tired after a day of studying."
            s intro concerned "Then the rain catches you!"
            s "That's a bit unlucky."
        "\"Nah, I was just wandering around. Getting some shopping done.\"":

            $ talker += 1
            s intro "Ahh."
            s intro concerned "It was a nice day for that... Until now."
            s "Unlucky!"
        "\"Uh, no. I was just trying to get home before the rain.\"":

            $ lover -= 1
            s intro concerned "Ah, I see."
            s "I suppose that didn't really work out."
    s intro "Well, hopefully the rain clears up soon."
    s "Although, in the meantime, I'd love to hear a little more!"
    if talker > 0:
        "I relaxed into my seat and began chatting with him."
        "It seemed so easy to talk about myself."
        if drink1:
            show mcbeer two
            "I hardly noticed my beer rapidly disappearing."
        if drinksoda:
            "I sipped at my soda."
        "I told him about my day while he listened, fully invested."
    else:

        "I adjusted my posture and looked back at him."
        "I guess the time will pass faster if I talk a bit."
        "I hesitantly told him about my day so far."
        if drink1:
            show mcbeer two
            "My beer disappeared as I kept taking swigs to fill awkward silences."
        if drinksoda:
            "I sipped at my soda in an effort to get out having to talk more."
    p "-and then... well. I ended up here."
    s intro bigsmile "So you have!"
    show women:
        alpha 1.0
        linear 0.5 alpha 0.0
    s intro "I suppose your bad luck is my good luck."
    hide women
    s "You've been fascinating so far!"
    show strade intro bigsmile
    "He chuckled, seeming totally pleased with the situation."
    if drink1:
        s intro "Hey, let me get you another drink!"
        menu:
            "\"Ah, sure. Why not?\"":
                $ drink2 = True

                s intro bigsmile "Good!"
                jump intro_getdrink
            "\"Are you sure..?\"":

                $ drink2 = True
                $ fighter -= 1
                $ crier += 1
                s intro bigsmile "Of course!"
                jump intro_getdrink
            "\"I think one is enough, haha!\"":

                $ joker += 1
                s intro question "Haha! All right, all right."
                jump intro_getdrinkcontinue
            "( Flirt ) \"Are you trying to get me drunk..?\"":

                $ drink2 = True
                $ lover += 1
                s intro laughing "Haha!"
                $ stat_love += 5
                s intro adoring "Well, I admit, I'd love to keep chatting."
                s intro bigsmile "If it costs me a few beers, then I will happily pay."
                jump intro_getdrink
            "\"No thanks. I'm good.\"":

                $ lover -= 1
                s intro bigsmile "All right."
                jump intro_getdrinkcontinue

    elif not drinksoda:
        s intro question "Are you sure you don't want a beer? I really don't mind!"
        menu:
            "\"Ah, sure. Why not?\"":
                $ drink1 = True
                s intro bigsmile "Great!"
                jump intro_getdrink
            "\"Are you sure..?\"":

                $ drink1 = True
                $ fighter -= 1
                $ crier += 1
                s intro bigsmile "Of course!"
                s intro "Please, don't worry. I'm happy to buy beers for such good company!"
                jump intro_getdrink
            "\"No thanks. I'm good.\"":

                s intro bigsmile "Haha, all right!"
                s intro knowing "I won't bug you about it again."
                jump intro_getdrinkcontinue
            "\"I said I don't want one.\"":

                $ fighter += 1
                s intro "So you did."
                s intro knowing "My mistake. I won't bug you about it again."
                jump intro_getdrinkcontinue
    else:
        s intro question "How's the soda?"
        s "I don't think I've ever gotten a soft drink here before, haha!"
        menu:
            "\"It's all right.\"":
                $ lover -= 1
                s intro bigsmile "Haha, well I suppose that's good enough!"
                jump intro_getdrinkcontinue
            "\"Honestly, I've had better.\"":

                $ joker += 1
                show strade intro laughing
                "He laughed in response."
                s intro concerned "Sorry about that, these guys probably don't check the machines enough."
                jump intro_getdrinkcontinue
            "\"It's great!\"":

                $ talker += 1
                s intro bigsmile "Ahh, I'm so glad!"
                jump intro_getdrinkcontinue
            "( Flirt ) \"I think the good company is making it taste better.\"":

                $ lover += 1
                s intro surprised "Oh!"
                s intro question "Do you think so?"
                $ stat_love += 5
                s intro adoring "I find things to taste better in good company too."
                jump intro_getdrinkcontinue

label intro_getdrink:
    hide strade
    hide tableshadow
    show bartender strade
    with quickdissolve
    "He left again, swiftly coming back with a drink."
    show strade intro behind emptybeer:
        xalign 0.5
        yalign 1.0
        yoffset -90
    show bartender
    show tableshadow behind strade
    with quickdissolve
    play sound "audio/sfx_mug.ogg" volume 0.5
    if drink2:
        show mcbeer three with quickdissolve
    else:
        show mcbeer one with quickdissolve
    "He slid it over to me and took another sip of his own."
    jump intro_getdrinkcontinue
label intro_getdrinkcontinue:
    show strade intro
    "He leaned back for a moment, looking behind me with a whistle."
    s intro concerned "Rain's still coming down like crazy."
    s intro "Hm, I suppose I haven't told you anything about myself yet!"
    show strade intro thinking
    "He stopped to consider for a moment."
    s "Well..."
    s intro "These days, when I'm not hanging around here, I'm usually working on the odd project."
    s "I started studying engineering in Europe, then moved here."
    s "I went to a university a few provinces away to continue with that."
    s intro bigsmile "But mortgages are cheaper here, haha!"
    "I raised my eyebrow."
    menu:
        "\"Engineering?\"":
            $ talker += 1
            s intro "Yeah, I really love it."
            s "I design and build machines."
            s intro adoring "The puzzle of making them more efficient, more reliable..."
            s intro "It's really quite addictive!"
        "\"The odd project?\"":

            $ talker += 1
            s intro "Oh sure, yeah."
            s "Mostly hobby projects, machines."
            s intro bigsmile "Although I also repair things for my neighbours, haha!"
            s intro "You can always come to me if you need a lawn mower fixed."
        "\"Really? That's interesting!\"":

            $ lover += 1
            s intro question "Is it? Haha!"
            s intro "I just love machines."
            s "Designing, researching, building."
            s intro bigsmile "It's all very exciting to me!"
        "Stay silent":

            $ talker -= 1
            s intro thinking "Anyway,"
            s intro "I'm mostly interested in machines."

    s intro "And I suppose I'm lucky too..."
    s "I managed to secure a few patents that are still paying royalties."
    if drink1 or drink2:
        s intro bigsmile "More income means more beers for my new friend!"
    else:
        s intro bigsmile "More income means more time at the bar, meeting new friends!"
    show strade intro laughing
    "He let out a deep laugh."
    "He really seems to be enjoying himself..."
    show strade intro
    if drink2:
        show mcbeer four
    elif drink1:
        show mcbeer two
    "He went on to gleefully explain a few engineering concepts."
    show man:
        alpha 1.0
        linear 0.5 alpha 0.0
    "Despite the fact that a lot of concepts went over my head..."
    hide man
    "His excitement in explaining them was infectious."
    if drink2:
        "I looked down at my empty beer."
        "Have we really been chatting so long?"
        s intro bigsmile "Let me freshen you up!"
    elif drink1:
        s "Still good with the one beer?"
        s intro bigsmile "I can get another one if you want!"
    else:
        jump intro_getdrink2continue
    menu:
        "\"Keep em' coming!\"":
            $ joker += 1
            $ talker += 1
            $ drunk = True
            s "You got it."
            jump intro_getdrink2
        "\"Thank you very much!\"":

            $ talker += 1
            $ drunk = True
            s intro "It's my pleasure!"
            jump intro_getdrink2
        "\"Please.\"":

            $ fighter -= 1
            $ drunk = True
            s "Haha, so polite still!"
            jump intro_getdrink2
        "\"I think I've had enough.\"":

            $ lover -= 1
            s intro concerned "Ah, of course."
            s intro bigsmile "I forget that not everyone is a heavyweight with beer, haha!"
            jump intro_getdrink2continue

label intro_getdrink2:
    show strade intro
    hide strade
    hide tableshadow
    show bartender strade
    with quickdissolve
    "{nw}"
    pause 1.5
    play sound "audio/sfx_mug.ogg" volume 0.5
    if drink2:
        if meme:
            show mcbeer five meme
        else:
            show mcbeer five
    elif drink1:
        show mcbeer three
    show strade intro behind emptybeer:
        xalign 0.5
        yalign 1.0
        yoffset -90
    show bartender
    show tableshadow behind strade
    with quickdissolve
    if meme and drink2:
        "He left and returned with a ~*Sanity Bar Special*~."
    else:
        "He left and returned with another glistening mug."
    "I could still hear the rain hammering at the roof of the building."
    "But it didn't bother me like before."
    show strade intro bigsmile
    "I gulped my drink."
    "This really isn't so bad!"
    show strade intro
    "The time seemed to slip by."
    if not drink2:
        if meme:
            show mcbeer five meme with quickdissolve
        else:
            show mcbeer five with quickdissolve
    "An hour passed in a blink as Strade kept bringing me new drinks whenever I ran dry."
label intro_getdrink2continue:
    show strade intro
    if talker > 0:
        "I found myself listening to him and talking about myself with a sense of ease."
    else:
        "I remained fairly quiet, but he seemed all too happy to fill the gaps in our conversation himself."
    if joker > 0:
        show strade intro bigsmile
        "Whenever I cracked a joke, he laughed heartily."
    else:
        "Our light conversation blended in with the comfortable buzz of the bar."
    if drunk:
        if meme:
            show mcbeer six meme with quickdissolve
        else:
            show mcbeer six with quickdissolve
    if drinksoda:
        show mcsoda two with quickdissolve
    show strade intro
    if lover > 0:
        "As he kept chatting away happily, I leaned in."
        "There's something attractive about him..."
    else:
        "As he kept chatting away happily, I leaned back."
        "This bar is so relaxing..."
    "I let myself lose track of time."
    "Drowsiness softened my thoughts."
    if fighter > 0:
        "I shook myself and sat up straight." with vpunchtiny
        s intro question "Hm, something up, buddy?"
        show strade intro
        p "Oh... I uh... just spaced out there."
        p "The atmosphere in here is making me feel a bit tired."
    else:
        "I slumped back into my chair." with vpunchtiny
        s intro question "You're starting to look a bit tired, buddy!"
        show strade intro
        "I yawned in reply."
        p "It's this bar! It's making me feel sleepy."
    s intro laughing "Bahaha! You're right!"
    s intro concerned "And I guess we've been at it for quite a while."
    "He looked over my shoulder and clicked his tongue in disapproval."
    s "The rain hasn't slowed down a bit."
    if waitinglie:
        s intro knowing "And it looks like your 'someone' never showed up..."
        "I tried to mask my surprise."
        "Right... I forgot I said that..."
    "I looked behind me to see the wall of water past the window myself."
    s intro "I guess we'll just have to get you home anyway."
    if meme:
        p "Oh, wait, I need to go the bathroom first."
        s intro surprised "Oh!"
        s intro concerned "You don't want to go in there."
        p "Huh? Why?"
        s intro "It's huge in there."
        p "... What."
        s intro concerned "Yeah. It's way too big."
        s intro sad "You'd never even reach the sink."
        p "What the hell are you talking about!?"
        s intro -sad "Let's just go!"
        p "Ok, fine..."
    else:
        p "Oh, yeah. It's getting late."
    if drunk:
        $ sanity -= 20
        "As I stood up, the blood seemed to rush out of my head." with vpunchtiny
        "I steadied myself on the table."
        s intro question "Had a bit too much to drink?"
        show strade intro laughing
        "He laughed warmly."
        s intro concerned "You certainly can't leave like that."
        s intro "Don't worry, I can drive!"
        "I squinted at the table."
        "He barely touched his beer..."
    else:
        "I stood up from the table and stretched."
        s "Let me walk you out, eh?"
        "I nodded in reply."
        "I was already envisioning my warm bed."
    scene black with dissolve
    play music barmusic volume 0.1 fadeout 1.0
    "The bar is much quieter now... I really lost track of time."
    "We walked past the last few patrons and pushed through the door."
    scene rain night with dissolve
    stop music
    play ambient rain volume 0.5
    "As it shut behind us, the soothing sound of the bar was abruptly silenced."
    "And we were left alone in the dark with the roaring rain."
    s intro wet "I parked just over here."
    if lover > 2:
        "His arm wrapped around my shoulders with a smile that seemed to know exactly how attractive I found him."
    elif fighter > 2:
        "His arm wrapped around my shoulders tightly."
        "As if he could sense my tension."
    else:
        "His arm wrapped around my shoulders."
    "Before I could protest, I was pushed into the sheet of falling water."
    if drunk:
        "The sudden splash of cold water on my face wasn't enough to sober me up."
        "I stumbled, and his grip tightened."
        "His firm embrace was the only thing keeping me upright as we walked forward."
        "I cursed myself for drinking so much."
        "This is a little embarassing..."
    else:
        menu:
            "Push his arm away":
                $ fighter += 1
                $ lover -= 1
                "I shoved at his arm."
                p "I can walk by myself..."
                "He didn't let go."
            "\"Ahh!\"":

                $ talker += 1
                "I spluttered, shocked at being drenched so immediately."
                s intro wet laughing "Haha!"
            "Keep pace with him":

                $ fighter -= 1
                "I scrunched my face against the onslaught of rain."
                "I kept up with him, eager to get back indoors."
            "Lean into him":

                $ fighter -= 1
                $ lover += 1
                "I couldn't help but lean into him a bit."
                "His firm grip was comforting, and I wanted to be out of this rain quickly anyway."

    "Which way are we going?"
    scene rain night:
        yalign 1.0
        easeout 0.5 yalign 0.0
    "It was hard to see in the dark."
    show brickwall:
        alpha 0
        xanchor 0.5
        yanchor 0.5
        xcenter 0.5
        yalign 0
        zoom 0.8
        easeout_expo 0.2 alpha 1.0 zoom 1.0
    pause 0.2
    if meme:
        play sound "audio/sfx_meme_squeak.ogg"
    else:
        play sound "audio/sfx_thump_with_shuffle.ogg"
    play ambient rain volume 0.25
    play music torture1
    "Suddenly, a brick wall emerged from the murk and slammed into my face." with vpunchhard
    "Strade's weight followed and ground me against the rough surface."
    menu:
        "Beg":
            $ talker += 1
            "I grunted under the pressure of his body."
            if drunk:
                p "Wait! Ugh... Please..."
                "I couldn't seem to get the words out."
                "My head was swimming."
            else:
                p "Wait! Please... whatever you're thinking, you don't need to do this!"
        "Cry":

            $ fighter -= 1
            $ crier += 2
            $ sanity += 10
            "I already felt like his body was crushing me."
            "I couldn't stop a sob from escaping."
            "What the hell was happening!?"
        "Scream":

            $ fighter += 1
            $ crier -= 1
            "I tried to scream as loud as possible."
            "With a sense of panic, I realized that his body was crushing the air from me."
            "What was left of my scream was swallowed by the rain..."
        "\"Woah! Aren't we moving a little fast?\"":

            $ joker += 1
            "I could feel his laugh shake my body in reply."
            s intro wet leer "I can't help myself..."
        "Remain silent":

            $ talker -= 1
            "I froze against the wall."
            "His body ground against me, as if daring me to say something."
            "I couldn't. I was too shocked to think."

    play sound "audio/sfx_clothing.ogg"
    "He shuffled for a moment, then wrenched my wrists together behind me." with vpunchtiny
    play sound "audio/sfx_ziptie2.ogg"
    "The sound of a zip tie closing sent a deep chill down my spine."
    "I tried to pull my wrists away from his grip, but another tie tightened around them."
    s intro wet smirk "Come on... Relax."
    "His hand slid over my mouth."
    s intro wet "It's time for you to come home."
    if not persistent.tutorialid3:
        $ renpy.show_screen('tutorial',message="Some choices may be {color=33cc00}hidden{/color}, depending on your status and personality.\nTry playing the game differently to see different options!",xplacement=340,yplacement=25,tutorialid="tutorialid4")
    menu:
        "Struggle to get free":
            $ fighter += 1
            $ lover -= 1
            "I twisted my body and threw all my weight to the side in an effort to escape."
            "To my surprise he let me go-"
            show brickwall:
                easeout 0.3 yalign 0.2
                easeout_expo 0.2 yalign 1.0
            pause 0.5
            play sound "audio/sfx_impact_bone.ogg"
            "Only to allow me to fall to my knees and lose balance, falling further onto my face." with vpunch
            "With my wrists tied behind my back, I couldn't get up."
            "I twisted again, desperate to get some purchase on the wet concrete."
            "He yanked me back up by my wrists." with vpunchtiny

        "???" if fighter <= 0:
            pass
        "Attack him" if fighter > 0:
            $ fighter += 1
            $ lover -= 1
            play sound "audio/sfx_impact.ogg" volume 0.5
            "I braced myself against the wall and kicked backwards at him." with vpunchtiny
            "My aim was true; I was rewarded with a sharp grunt of pain."
            "I twisted my body away from him and tried to get poised to run-"
            $ health -= 10
            $ sanity -= 10
            play sound "audio/sfx_impact_thud.ogg"
            "But a hand gripped the back of my head and slammed it against the wall." with vpunchhard
            s intro wet laughing "Ah hah!"
            s intro wet smirk "You {i}are{/i} a feisty one..."
            "I slumped against him, my head was pounding." with vpunchtiny
            s "{nw}"
            $ stat_love += 10
            s intro wet horny "I like that a lot."
        "Bite his hand":

            $ fighter += 1
            $ lover -= 1
            "I maneuvered my head and bit down on his hand as hard as I could."
            s intro wet hurt "Waugh!" with vpunchtiny
            "I expected him to jump backwards... to get away from me."
            "But he didn't."
            "I realized he was breathing hard next to my ear."
            s intro wet leer "A biter huh?"
            "His hand snaked up my neck."
            s "{nw}"
            $ stat_love += 5
            s intro wet horny "I like that."

        "???" if joker <= 2:
            pass

        "Lick his hand" if joker > 2:
            $ joker += 1
            s intro wet laughing "Hahaha!"
            s "What is THAT?"
            "He tilted my head to the side, as if he was asking a question with my body."
            s "{nw}"
            $ stat_love += 5
            s intro wet horny "You're strange... and cute."
        "Relax and do as he says":

            $ fighter -= 1
            "He's too heavy..."
            if drunk:
                "And I'm too drunk to even walk straight."
            "I'm better off saving my energy."
            "I relaxed my body against his, trying to show him that I wasn't going to resist."
            s intro wet smirk "Theeere you go."

    play sound "audio/sfx_clothing.ogg" volume 0.5
    "A thick piece of fabric was pulled around my mouth, tightened and tied quickly behind my head."
    scene black with quickdissolve
    "Then another... a blindfold."
    "I tried to quell a sense of rising panic."
    "He gripped my shoulder again and started pushing me along."
    "I can't see... I can't scream..."
    "My mind raced, hoping that someone would see what was happening."
    "But the pounding rain on my head washed that thought away."
    "Of course. Everyone is inside."
    "I stumbled forward, blind and completely helpless."
    "Until we finally stopped, maybe just half a block away."
    play sound "audio/sfx_trunk.ogg"
    "A beep and a click..."
    "No..."
    play sound "audio/sfx_clothing.ogg"
    "I was pushed forward until I fell over the bumper of a car." with vpunchtiny
    s intro wet laughing "Come on, now!"
    play sound "audio/sfx_thump_with_shuffle.ogg"
    "Another shove and a lift... and I was inside what I was sure was a trunk."
    s intro wet smirk "See you at home, buddy!"
    play sound "audio/sfx_trunk_close.ogg"
    play ambient rain volume 0.04
    stop music
    "The trunk slammed shut." with vpunchtiny
    "..."
    "Some insane part of my mind felt like it was worth focusing on being warm and out of the rain."
    play music "audio/sfx_car.ogg" volume 0.5 noloop
    "The sound of the engine brought me back to reality."
    play sound "audio/sfx_impact.ogg" volume 0.1
    "I tried to kick at the trunk, but nothing gave at all." with hpunchtiny
    "My feet hurt."
    "My head hurts..."
    "I squeezed my eyes shut and tried to stay calm as I was rocked back and forth by the car's movements."
    "I couldn't tell if it was my panic playing with my sense of time or not, but..."
    "The drive seemed to take forever."
    stop ambient
    play sound "audio/sfx_trunk_close.ogg" volume 0.3
    "Eventually, I heard the pop of the driver's door opening."
    "My heart started hammering again."
    play sound "audio/sfx_trunk.ogg"
    play ambient basement
    "A click and whoosh of air told me the trunk was open."
    play music suspense
    s surprised "Ahhhh... look at you..."
    s cute "You are so {i}cute{/i} like that!"
    "I tried to protest, but the fabric gag muffled anything I could possibly say."
    play sound "audio/sfx_clothing.ogg" volume 0.3
    "Hands clamped around my shoulders and pulled me out of the trunk." with vpunchtiny
    "I wobbled, trying to stand."
    "He steadied me."
    s -cute "Come on, just a bit further."
    "He sounded excited. Like I was blindfolded because he was going to surprise me with a gift."
    "He guided me firmly across the floor."
    "It was warm. Quiet. No rain..."
    "This must be a garage."
    "I felt myself pushed through the threshold of a door."
    s "Okay, be careful here."
    s "These are stairs, down."
    "I pushed a toe forward until the ground disappeared."
    "Fear pulsed through me."
    "Would he lie? What if it just drops-"
    "He forced me forward until I had to find the next stair to steady myself." with vpunchtiny
    "My half whimper, half sigh of relief was muffled by the gag."
    "I continued my forced march down the stairs as I considered my position."
    "If that was a garage... this must be a basement."
    "I lurched forward; there was no next step. I'd reached the bottom."
    "He pushed me further, just a few steps, and then stopped."
    "Is this it..? Is he going to kill me now?"
    "He clicked his tongue."
    s interested "You're soaked..."
    "He was right. I was shivering."
    s -interested "Just a second."
    "I don't know what he expected me to do other than wait. I can't even see."
    play sound "audio/sfx_rummage.ogg"
    "I focused on the sound of a drawer being rifled through."
    "Then-"
    "I froze as a sharp point pressed lightly under my chin."
    s "This is a knife."
    s sadistic "I'm going to cut your clothes off."

    menu:
        "Get away from him":
            $ fighter += 1
            $ lover -= 1
            "I instinctively lurched backwards from the point."
            play sound "audio/sfx_impact_pole.ogg"
            "My head collided dully with something behind me." with vpunchtiny
            "I tried to step back, but couldn't."
            "There was some kind of pole behind me."
            s "Stay {i}still{i}."
            s relaxed "I'm not planning to hurt you yet."
        "Protest":

            $ talker += 1
            $ lover -= 1
            "I shook my head and tried to say no."
            "It was pretty clear, despite the fabric stuffed in my mouth."
            s relaxed "Shh shh shh..."
            "He chuckled lightly."
            s loving "Relax. I don't plan to hurt you yet."
        "Let him do it":

            $ fighter -= 1
            "I gulped and stood still."
            "What else can I do?"
            s loving "Don't worry. I'm not going to hurt you yet."
    s -relaxed -loving "I'm just getting those wet clothes off you."
    play sound "audio/sfx_cloth_tear.ogg" volume 0.3
    "The word 'yet' was echoing in my head as I heard a swift rip of fabric."
    "I gasped involuntarily as my wet clothing was peeled away from me."
    "Soon, I was standing there in nothing but my underwear."
    "My arms were bound... I couldn't even cover myself."
    s "No need to be shy here!"
    s relaxed "By the time we're done, you won't be worried about that at all!"
    "I wanted to argue, but two heavy hands gripping my shoulders cut off my train of thought."
    s sadistic "Sit."
    "They pushed me down with the command." with vpunchtiny
    menu:
        "Sit down on the floor":
            $ fighter -= 1
            "I let him guide me to the floor."
        "Resist him":
            $ fighter += 1
            "I shoved back against him and screamed into my gag." with vpunchtiny
            s surprised "Ha!"
            $ health -= 5
            play sound "audio/sfx_impact_thud.ogg"
            "His hands suddenly pushed hard, sending me to the floor in a heap." with vpunch
    "My arms rubbed up against a metal pole."
    s loving "Just relax."
    "His voice was coming from behind me now."
    "The zip ties holding my wrists together were sliced away."
    play sound "audio/sfx_tape.ogg"
    "Before I could comprehend my freedom, I was frozen by the characteristic rip of duct tape."
    "My arms were pulled tight behind me and bound around the pole." with hpunchtiny
    "The cloth in my mouth was pulled away."
    $ save_name = "Night Zero - " + player_name
    if len(persistent.endings) >= 21:
        $ dreaming = renpy.random.choice(["box", "city", "mountain", "desert", "winter", "reflection", "river"])
    else:
        $ dreaming = renpy.random.choice(["box", "city", "mountain", "desert", "winter", "reflection"])
    scene basement
    show strade
    with eyedissolve_open
    play music suspensestrade
    "Then the blindfold was finally lifted from my face."
    if meme:
        s rumble "Boo!" with vpunch
        p "Ahh!"
        s laughing "I got you!"
    s question "Comfy?"
    show strade -question
    menu:
        "\"Is that a trick question!?\"":
            $ joker +=1
            $ talker +=1
            show strade relaxed
            p "No, I'm not {i}comfy!{/i}"
            p "You shoved me in a trunk, you, you-"
        "Scream for help":
            $ fighter +=1
            $ lover -= 1
            show strade surprised
            p "{size=30}HELP!!! SOMEONE HELP ME! THIS GUY KIDNAPPED ME!{/size}" with vpunchtiny
            show strade relaxed
            if crier > 1:
                "My voice cracked."
            else:
                "I strained, desperately listening for some kind of evidence that anyone could hear me."
            pause 1.0
            "Were those footsteps upstairs?"
            pause 1.0
            $ sanity -= 10
            "Silence..."
            s "{nw}"
            $ stat_love += 5
            s bigsmile "Ah... You have healthy lungs on you!"
        "( Lie ) \"Yes...\"":
            $ fighter -=1
            if waitinglie:
                $ lie2 = True
                s question "Is that so?"
                s knowing "... You've been a little dishonest with me so far, haven't you?"
                s bigsmile "That's all right, though!"
                $ stat_love += 5
                s -bigsmile "I like that."
                s smile "You're like a puzzle... I'll find that honest picture."
            else:
                s question "... Really?"
                s smile "Well, I'm glad!"
        "Don't answer him":
            $ talker -=1
            s relaxed "..."
            s neutral "Well, I suppose it was a bit of a silly question."
    s neutral "Anyway-"
    s smile "Now you're dry, so you won't freeze."

    s thinking "I want you to be... {size=12}wie sagt man wachsam?{/size}"

    s bigsmile "Properly awake tomorrow!"
    menu:
        "\"Tomorrow!?\"":
            $ talker += 1
            show strade neutral
            p "What do you mean {i}\"tomorrow\"?{/i}"
        "\"...\"":
            pass
    s shy "I admit, I'm very excited to get started... But..."
    s relaxed "It's a bit late, and I want to be properly awake too."
    s bigsmile "So get some sleep!"
    "He turned towards the stairs."
    menu:
        "\"Wait!\"":
            s question "Hm?"
            menu:
                "Beg to be let go":
                    $ fighter -= 1
                    $ lover -= 1
                    $ crier += 1
                    p "Please, I don't know what I did, but I'm sorry!"
                    show strade relaxed
                    p "Or, uh, if you want something, I..."
                    if crier > 1:
                        "I swallowed hard, trying not to cry."
                    p "I don't have much money on me, but-"
                    s "{nw}"
                    $ stat_love += 5
                    s knowing "Begging already?"
                    s "We haven't even gotten started yet!"
                    s laughing "Haha!"
                    s neutral "Don't worry. Just rest for now."
                "Threaten him":
                    $ fighter += 1
                    $ lover -= 1
                    p "You're not getting away with this!"
                    show strade relaxed
                    p "The police are going to find out I'm missing, and that bar definitely has a camera!"
                    p "And if they don't get you, I'll fucking-"
                    s knowing "It has four cameras."
                    p "... What?"
                    $ sanity -= 10
                    s "The bar has four cameras."
                    s "Two are in the back, so I don't really need to worry about them."
                    show strade camremote with quickdissolve
                    "He held up something that looked like a remote car starter."
                    s "But they'll all be down. I knew as soon as I saw your face."
                    show strade smile with quickdissolve
                    s "{i}Must have been the storm!{/i}"
                    show strade laughing
                    "He laughed."
                    s knowing "So don't worry."
                    s neutral "Get some rest."
                "\"Are you going to kill me?\"":
                    $ talker += 1
                    show strade thinking
                    "He seemed to consider the question."
                    s knowing "Yes, I think so."
                    $ sanity -= 10
                    "My blood seemed to run cold."
                    p "You... what?"
                    s relaxed "Try not to worry."
                    s neutral "It's better if you get some rest."
                    "How the hell am I supposed to 'not worry'!?"
                "\"Why?\"":
                    $ talker += 1
                    $ crier += 1
                    show strade neutral
                    p "Why me? Why are you doing this?"
                    p "Did I do something to you!?"
                    s thinking "Hmm..."
                    s smile "You made me excited!"
                    s bigsmile "I want to get to know you."
                    s knowing "{i}The real you.{/i}"
                    s neutral "So rest. We'll talk again tomorrow."
        "Let him go":
            pass
    show strade at leaveleft
    hide strade
    "I watched him bound up the stairs, whistling happily."
    play sound "audio/sfx_light.ogg"
    queue sound "audio/sfx_door_close.ogg"
    show basement dark
    stop music fadeout 1.0
    "The heavy sound of a door closing seemed to jumpstart my panic."
    "He's really just leaving me down here!?"
    "I twisted my wrists and pulled at the bindings." with hpunchtiny
    "I can't..."
    "I tried to calm down."
    show basement dark:
        easein 1.0 xalign 0.25
        easeout 1.0 xalign 0.5
        easein 1.0 xalign 0.75
    "I started examining the space around me."
    show basement dark:
        easein 0.2 xalign 0.5
    "Seems like a mostly regular basement..."
    show basement dark:
        xalign 0.5
    "Although a few tools sent a shiver up my spine."
    show basement dark:
        easein 0.2 yalign 0.0
    "Muffled talking caught my attention."
    show basement dark:
        yalign 0.0
    p "Huh?"
    "It was him, I could tell... but..."
    "Who is he talking to?"
    "I could hardly hear, but it sounded like another man."
    menu:
        "Scream at the other voice for help":
            $ fighter +=1
            p "{size=30}HEY!!!{/size}" with vpunchtiny
            p "{size=30}HELP ME! HE'S CRAZY!{/size} {size=25}HE'S GONNA KILL ME!{/size}"
            p "Please..."
            "The voices stopped for a moment."
            "They heard me!"
            pause 1.0
            "... They started talking again."
            $ sanity -= 10
            "My hope died as quickly as it arrived."
            "Whoever he's talking to..."
            "I don't think they're going to help me."
        "Try to get some rest":
            "I took a deep breath."
    show basement dark:
        easein 1.0 yalign 0.5
    "There's no point in fighting anymore."
    show basement dark:
        yalign 0.5
    "If I sleep, maybe I'll have enough energy to try and escape tomorrow."
    show black:
        alpha 0.0
        linear 5.0 alpha 1.0
    if fighter > 0:
        "He might make a mistake, and I'll need to react fast."
        "I have to."
    else:
        "If someone like me could ever escape..."
        "I shook the thought from my mind."
        "I have to try..."
    pause 1.0
    "The fear finally started giving way to exhaustion."
    "I slowly drifted into a restless sleep."
    stop ambient fadeout 1.0
    show pitchblack onlayer screens zorder 200 with quickdissolve
    pause 2.0
    hide pitchblack onlayer screens with quickdissolve
    $ save_name = "Day One - " + player_name
    play ambient basement fadein 0.5
    "Something was nudging me." with hpunchtiny
    scene basement
    show strade knee
    with eyedissolve_open
    play sound "audio/sfx_bowed_sting.ogg"
    play music "<silence 1.5>"
    queue music suspensestrade fadein 0.5
    s "Hey."
    s "Are you awake yet?"
    "My memory flooded back to me, bringing fresh panic in its wake."
    s knee gentleblush "You are very cute when you're asleep, you know."
    s knee laugh "I thought coming down the stairs would wake you up, haha!"
    show strade knee
    "No... this can't be real..."
    s knee gentle "You might have slept better than me, actually!"
    s knee "I was so excited to play with you, I couldn't rest!"
    s "Ahh..."
    s knee knife "But now we can finally get started."
    "He held up a gleaming knife."
    s knee knifethink "I thought about all the things I could do."
    $ statbars = True
    show screen bar_HP
    show screen bar_sanity
    $ store_health = health
    $ store_sanity = sanity
    $ health = 1
    $ sanity = 1
    s "{w=0.25}{nw}"
    $ stat_health += (store_health - 1)
    s "{w=0.05}{nw}"
    $ stat_sanity += (store_sanity - 1)
    s knee knife "But I think... let's start simple!"
    hide strade with quickdissolve
    show basement:
        easeout 0.1 yalign 0.4
    pause 0.1
    show strade close with quickdissolve
    "He moved close to me."
    "I instinctively shuffled, trying in vain to get away from him."
    "A hand cupped my face."
    s "Where should we start?"
    s close knife "Your leg looks soft..."
    show strade close cut
    "I couldn't think. I just stared at the knife as he lowered it to my exposed skin."
    "His grip on my face tightened."
    s close manic "Don't worry, I'll make sure to go slow~"
    $ stat_health -= 2
    show strade close cut
    play music torture1 fadeout 0.5 fadein 0.5
    "He dragged the blade across my skin, slowly, as he promised."
    hide screen bar_HP
    hide screen bar_sanity
    menu:
        "\"WHAT THE FUCK!?\"":
            $ talker += 1
            $ fighter += 1
            $ lover -= 1
            if talker <= -2 and not talker_surprise:
                $ talker_surprise = True
                call mercurial_checker from _call_mercurial_checker
                $ talker = 0
                s close surprised "Oh!? This is a surprise!"
                s close "You've been so quiet until now~"
                $ stat_love += 3
                s close manic "So this is what it takes to get you to 'open up' hm?"
            else:
                s close laugh "Ah hah!"
                $ stat_love += 3
                s close manic "You're so spirited~"
        "\"Is that all you got?\"":
            $ joker += 1
            if meme:
                s close sad "Yeah :("
                s close "Oh wait, no it isn't!"
                show strade close manic
                $ stat_health -= 5
                show strade close cut
                "He tilted the knife, pushing the point deep into my leg."
            else:
                show strade close surprised
                "I asked him through gritted teeth."
                show strade close manic
                "A knowing look flashed in his eyes."
                $ stat_health -= 5
                show strade close cut
                "He tilted the knife, pushing the point deep into my leg."
                s close manic "I think you and I both know it isn't!"
        "Beg":
            $ fighter -= 1
            $ crier += 1
            show strade close surprised
            p "Please! Stop!!!"
            s "{nw}"
            $ stat_love += 4
            s close slutty "Ahh... but we're just getting started!"
        "Cry":
            $ crier += 2
            show strade close surprised
            "I couldn't help it."
            show strade close cry
            "The shock of pain brought that telltale heat to my eyes."
            "I felt tears drip down my face, along with the blood on my leg."
            $ stat_love += 6
            "Did his hand on my face just tremble?"
        "Try not to react":
            $ talker -= 1
            $ fighter += 1
            $ crier -= 1
            show strade close
            "I clenched my jaw and sucked in a breath."
            "It hurt but it wasn't anything I couldn't handle."
            "I refused to give him the satisfaction."
            s "{nw}"
            $ stat_love -= 4
            s close bored "Hmm..."
    hide strade with quickdissolve
    show basement:
        easeout 0.1 yalign 0.6
    pause 0.1
    show strade close2 lookdown:
        yalign 0.9
    with quickdissolve
    "He shifted his weight, seeming to renew his excitement."
    "His hand finally left my face as he steadied himself."
    show strade close2
    "He moved the knife edge against my skin next to the original cut."
    hide screen bar_HP
    hide screen bar_sanity
    menu:
        "Struggle":
            $ fighter += 1
            "{nw}"
            $ stat_health -= 20
            "I tried to jerk my leg out of the way, but it only caused the edge to cut much deeper." with hpunch
        "Stay still":
            $ stat_health -= 2
            "I stifled a yelp as the edge tore my skin apart."
            $ stat_health -= 5
            "He increased the pressure and the speed."
    "My blood clung to the edge of the knife in his shaking hand."
    show basement:
        easeout 0.1 yalign 0.4
    show strade close2:
        easeout 0.1 yalign 0.0
    pause 0.1
    "I glanced back up to him and realized he was still watching me."
    "Had he looked down at all!?"
    $ stat_health -= 15
    show strade close2 sadistic
    show effect_bloodsplatter onlayer transient
    "I cried out as a deep gash was slashed into my leg." with hpunchtiny
    s close2 chillsmirk "I knew it..."
    $ stat_love += 5
    s close2 warm "I knew you would be good. I could tell!"
    "His free hand slid over my thigh, roughly teasing my fresh open wounds."
    s "Show me more..."
    show strade close2 lookdown
    "He positioned the tip of the knife to point straight down into my thigh."
    hide screen bar_HP
    hide screen bar_sanity
    menu:
        "\"WAIT!\"":
            show strade close2 sadistic
            pause 0.2
            pass
        "Prepare yourself":
            show black with eyedissolve_close
            "I scrunched my eyes shut and tried to brace myself."
        "\"What happened to 'going slow'!?\"":
            $ joker += 1
            show strade close2 laugh
            "He laughed in response."
            s close2 warm "Oh... I know..."
            s "I really should, but..."
            show strade close2 sadistic
            "{w=0.2}{nw}"
        "\"I'll do anything you want!\"":
            $ fighter -= 1
            "He pressed the point into my leg just a little, then stopped."
            s close2 "Really?"
            p "I... of course!"
            show strade close2 thinking
            "He took a moment to think."
            s close2 interested "If I give you this knife, will you cut yourself for me?"
            hide screen bar_HP
            hide screen bar_sanity
            menu:
                "\"What!? I'm not doing that!\"":
                    $ fighter += 1
                    s close2 smile "Okay!"
                    "I didn't have time to react."
                    show strade close2 sadistic
                    "{w=0.2}{nw}"
                "\"I... can't do that...\"":
                    $ fighter -= 1
                    $ crier += 1
                    s close2 warm "Don't worry. I won't make you."
                    "I didn't have time to react."
                    show strade close2 sadistic
                    "{w=0.2}{nw}"
                "\"Okay. I'll do it.\"":
                    show strade close2 interested
                    if fighter > 1:
                        "If he gives me the knife..."
                        "I could have a chance!"
                    else:
                        "I can at least... try and make it hurt less..."
                    s close2 smile "All right! Let's see what you can do."
                    show strade close2 smile at leaveleft
                    hide strade
                    "He got up and moved behind me."
                    "I stiffened as I felt his knife slip between my wrists."
                    play sound "audio/sfx_cut.ogg"
                    "But he only sliced through the tape."
                    show strade close at enterright
                    s "Show me."
                    "He flipped the knife in his hand and held the handle out to me."
                    "I took it slowly."
                    "My mind was racing."
                    "My hands are free. I have the knife."
                    s close slutty "Cut yourself. Anywhere you like."
                    hide screen bar_HP
                    hide screen bar_sanity
                    menu:
                        "Attack him":
                            $ lover -= 1
                            $ fighter += 3
                            show strade close:
                                easein 10 zoom 1.05
                            show basement:
                                yalign 0.4
                                easein 10 blur 20 zoom 0.95
                            "I felt the weight of the knife in my hand."
                            "I adjusted my grip- solid connection."
                            "I have to move fast. I need to get my legs beneath me!"
                            "I shifted my stiff legs from sitting to crouching- I demanded speed and they seemed to scream in protest."
                            "I locked my eyes on my target."
                            show strade close manic
                            "He saw me change position, yet he didn't move."
                            "A warning flashed in my head."
                            show strade close surprised:
                                pause 0.2
                                easein 0.2 zoom 1.1
                            show black:
                                alpha 0
                                pause 0.2
                                easein 0.2 alpha 1.0
                            stop music fadeout 0.5
                            "I ignored it and lunged."
                            show black with vpunch
                            pause 1.0
                            play sound "audio/sfx_impact_thud.ogg"
                            hide strade
                            hide black
                            show basement:
                                yalign 1.0
                                blur 0
                            with eyedissolve_open
                            play music torture1 fadein 1.0
                            "His weight was crushing me."
                            "He sidestepped my lunge and forced me to the ground before I could properly register my failure."
                            "Of course he was expecting it..."
                            play sound "audio/sfx_knife_drop.ogg"
                            "My arm was wrenched behind my back so hard that I dropped the knife." with hpunchtiny
                            s relaxed "I had a feeling you would try that~"
                            "His face was right next to my ear."
                            s loving "But you're too slow. Not a very good position to start with."
                            $ stat_sanity -= 5
                            "He shoved his weight down through his knee into my back, forcing the air from my lungs with a wheeze." with vpunchtiny
                            s sadistic "Not a very good position now, either!"
                            $ stat_health -= 10
                            "I screamed as he shoved a finger into one of my knife wounds." with vpunchtiny
                            "He laughed behind me in the same warm way he had in the bar."
                            s relaxed "Come on."
                            s loving "Let's put you back."
                            "His weight finally left my back and I sucked in a welcome breath of air."
                            show basement:
                                easein_bounce 0.5 yalign 0.4
                            "I let him drag me back to the pole and bind my wrists again without a struggle."
                            show basement:
                                yalign 0.4
                            $ stat_sanity -= 15
                            if sanity <= 0 or health <= 0:
                                jump healthsanitydeath
                            "He'd already won."
                            label day1_backtothegrind:
                                show strade close2 thinking at enterright:
                                    yalign 0.0
                                s "Now... where were we?"
                                show strade close2 sadistic
                                "I saw the flash of the knife I'd dropped, but there was no time to react."
                                "{w=0.2}{nw}"
                        "Obey him":
                            $ fighter -= 1
                            hide strade with quickdissolve
                            show basement:
                                easein 0.25 yalign 0.8
                            pause 0.25
                            show strade self with quickdissolve
                            "I held the knife gingerly and looked down at my bleeding leg."
                            "I'll just... do it fast."
                            play music torture2
                            show self hand down with quickdissolve
                            "I positioned the knife over my other thigh."
                            "I took a deep breath, and steadied my shaking hand."
                            $ stat_health -= 5
                            hide self hand
                            show cut1
                            "I slashed in an exaggerated motion." with hpunchtiny
                            "I looked down and saw a thin red line blossom."
                            s "Haha!"
                            show strade self:
                                easein 0.1 yalign 0.0
                            show cut1:
                                easein 0.1 yalign 0.0
                            show basement:
                                easein 0.1 yalign 0.5
                            s "Come on. You know that wasn't a real one."
                            "I bit my lip."
                            "I knew that wouldn't be good enough."
                            show basement:
                                easein 0.25 yalign 0.8
                            show strade self:
                                easein 0.25 yalign 1.0
                            show cut1:
                                easein 0.25 yalign 1.0
                            pause 0.5
                            show self hand down with quickdissolve
                            "I moved the knife back to its original position."
                            $ stat_health -= 5
                            hide self hand
                            show cut2
                            "Then sliced quickly, wincing at the fresh spark of pain." with hpunchtiny
                            show strade self excited:
                                easein 0.1 yalign 0.0
                            show cut1:
                                easein 0.1 yalign 0.0
                            show cut2:
                                easein 0.1 yalign 0.0
                            show basement:
                                easein 0.1 yalign 0.5
                            s "Good... that was good."
                            "He's... breathing pretty hard."
                            s "Let's have one more. Try a little deeper."
                            show strade self excited:
                                easein 0.1 yalign 1.0
                            show cut1:
                                easein 0.1 yalign 1.0
                            show cut2:
                                easein 0.1 yalign 1.0
                            show basement:
                                easein 0.1 yalign 0.8
                            "Deeper?"
                            $ stat_sanity -= 15
                            "I guess... it wasn't so hard."
                            show self hand stab with quickdissolve
                            play sound "audio/sfx_squeeze.ogg"
                            "I gripped the knife as if to squeeze the life out of it."
                            "And I held it, point down, over my thigh."
                            "This is what he wanted, right?"
                            $ stat_sanity -= 5
                            "Just get it over with!"
                            show black with eyedissolve_close
                            pause 0.5
                            show effect_bloodsplatter_thick onlayer transient
                            $ stat_health -= 15
                            play sound "audio/sfx_knife_stab.ogg"
                            "I plunged the blade into my leg and screamed." with vpunchtiny
                            show cut3 behind black
                            hide self
                            hide black with eyedissolve_open
                            s self blush "Ahhhh...."
                            show strade self blush:
                                easein 0.1 yalign 0.0
                            show cut1:
                                easein 0.1 yalign 0.0
                            show cut2:
                                easein 0.1 yalign 0.0
                            show cut3:
                                easein 0.1 yalign 0.0
                            show basement:
                                easein 0.1 yalign 0.5
                            s "Look at you..."
                            $ stat_health -= 2
                            "I shakily pulled the knife from my flesh."
                            "A surge of blood followed the blade."
                            s "You did {i}wonderfully{/i}."
                            p "I... I..."
                            s self "Let's put you back on the pole, hm?"
                            show strade self at leaveleft
                            hide strade
                            pause 0.5
                            show cut1:
                                easein 0.1 yalign 1.0
                            show cut2:
                                easein 0.1 yalign 1.0
                            show cut3:
                                easein 0.1 yalign 1.0
                            show mc legs behind cut3, cut2, cut1:
                                easein 0.1 yalign 1.0
                            show basement:
                                easein 0.1 yalign 0.8
                            "I watch blood gush from my body."
                            "He's going to kill me. He's going to kill me like this."
                            "Slowly."
                            "It's going to hurt."
                            $ store_sanity = sanity
                            $ stat_sanity -= 100
                            show self hand up with quickdissolve
                            "What if..."
                            hide screen bar_HP
                            hide screen bar_sanity
                            menu:
                                "Stab yourself":
                                    hide self hand with quickdissolve
                                    "I moved the blade over my chest, calculating the position of my heart."
                                    hide cut1
                                    hide cut2
                                    hide cut3
                                    hide mc
                                    with quickdissolve
                                    show basement:
                                        easein 0.1 yalign 0.4
                                    pause 0.1
                                    show strade knifestruggle at pulse with quickdissolve
                                    s "Hey- HEY!"
                                    show strade knifestruggleanim
                                    play music struggle
                                    if persistent.timermenus:
                                        hide screen bar_HP
                                        hide screen bar_sanity
                                        window hide
                                        $ renpy.choice_for_skipping()
                                        $ _skipping = False
                                        show screen struggle(5.0,1.0,"Struggle!","struggle1win","struggle1lose")
                                        $ renpy.pause(hard=True)
                                    else:
                                        hide screen bar_HP
                                        hide screen bar_sanity
                                        menu:
                                            "Do it":
                                                label struggle1win:
                                                    $ _skipping = True
                                                    if persistent.timermenus:
                                                        $ renpy.pause(1.0,hard=True)
                                                        show screen bar_HP
                                                        show screen bar_sanity
                                                    stop music
                                                    pause 0.2
                                                    if struggleminute == True and achievement.has("ach_tired_finger") != True:
                                                        $ persistent.ach_tired_finger = True
                                                        $ achievement.grant("ach_tired_finger")
                                                        $ renpy.notify("{image=diamond} Achievement Unlocked: TIRED FINGER")
                                                        init:
                                                            $ achievement.register("ach_tired_finger")
                                                            $ achievement.sync()
                                                            $ renpy.save_persistent()
                                                            if persistent.ach_tired_finger == True and achievement.has("ach_tired_finger") != True:
                                                                $ achievement.grant("ach_tired_finger")
                                                                $ achievement.register("ach_tired_finger")
                                                                $ achievement.sync()
                                                    play sound "audio/sfx_knife_stab.ogg"
                                                    $ stat_health -= 100
                                                    $ stat_sanity -= 100
                                                    hide strade
                                                    show black
                                                    pause 0.2
                                                    show effect_bloodsplatter onlayer transient with vpunchtiny
                                                    pause 0.8
                                                    show strade close devastated with quickdissolve
                                                    "My hands slipped through his and the blade slipped between my ribs."
                                                    scene red with dissolve
                                                    play sound "audio/sfx_clothing.ogg" volume 0.2
                                                    "My body crumpled as his frustrated yelling became meaningless sound."
                                                    "The cold concrete floor was the last thing I felt."
                                                    stop ambient fadeout 0.5
                                                    $ deathmessage = "You killed his party"
                                                    $ persistent.endings.add("You killed his party")
                                                    $ persistent.deathcounter += 1
                                                    $ persistent.deathtokens += 1
                                                    $ renpy.save_persistent()
                                                    jump death
                                            "Hesitate":

                                                label struggle1lose:
                                                    $ _skipping = True
                                                    if persistent.timermenus:
                                                        $ renpy.pause(1.0,hard=True)
                                                        show screen bar_HP
                                                        show screen bar_sanity
                                                    if struggleminute == True and achievement.has("ach_tired_finger") != True:
                                                        $ persistent.ach_tired_finger = True
                                                        $ achievement.grant("ach_tired_finger")
                                                        $ renpy.notify("{image=diamond} Achievement Unlocked: TIRED FINGER")
                                                        init:
                                                            $ achievement.register("ach_tired_finger")
                                                            $ achievement.sync()
                                                            $ renpy.save_persistent()
                                                            if persistent.ach_tired_finger == True and achievement.has("ach_tired_finger") != True:
                                                                $ achievement.grant("ach_tired_finger")
                                                                $ achievement.register("ach_tired_finger")
                                                                $ achievement.sync()
                                                    stop music fadeout 0.5
                                                    show black
                                                    "He gripped my wrist and tore the knife out of my hand roughly." with hpunch
                                                    hide strade
                                                    show strade close worried
                                                    hide black
                                                    with dissolve
                                                    if meme:
                                                        s "Ahhh!"
                                                        s close surprised "Nooo don't kill yourself, you're so sexy aha."
                                                        p "Hurgh?"
                                                    else:
                                                        s "You're giving me a heart attack!"
                                                        "He was shaking."
                                                        "It slowly dawned on me that I was too."
                                                    s close surprised "Heh... haha!"
                                                    $ stat_love += 6
                                                    s close manic "I didn't expect that!"
                                                    s close slutty "I guess I can't be handing you a knife anymore, huh?"
                                                    "I was barely listening to him."
                                                    $ stat_sanity += (store_sanity - 20)
                                                    show strade close slutty at leaveright
                                                    hide strade
                                                    "Was I really about to..?"
                                                    s loving "Come on, you."
                                "Forget about it":
                                    stop music fadeout 0.5
                                    pause 0.5
                                    $ stat_sanity += store_sanity
                                    hide self hand with quickdissolve
                                    "No... That's crazy."
                                    "I have to survive."
                                    "I just... need to wait for my chance."
                                    play sound "audio/sfx_knife_drop.ogg"
                                    "I felt the knife slip from my hand."
                            hide mc
                            hide cut1
                            hide cut2
                            hide cut3
                            hide self
                            with quickdissolve
                            if sanity <= 0 or health <= 0:
                                jump healthsanitydeath
                            show basement:
                                easein_bounce 0.5 yalign 0.5
                            "Then my arms were pulled back behind me and bound with new tape." with hpunchtiny
                            jump day1_backtothegrind
    show black with eyedissolve_close
    pause 0.5
    show effect_bloodsplatter_thick onlayer transient
    $ stat_health -= 15
    play sound "audio/sfx_knife_stab.ogg"
    play music torture2
    "I screamed as he plunged the blade deep into my leg." with vpunchtiny
    hide black with eyedissolve_open
    show basement:
        easein_bounce 0.3 yalign 0.6
    show strade close2 sadistic:
        easein_bounce 0.3 yalign 0.9
    "I slumped over my mangled lap."
    "My heart was pounding, spilling my blood out onto the stained floor."
    "Another rhythm crept into my consciousness."
    "He was panting."
    show basement:
        easein 0.3 yalign 0.4
    show strade close2 sheepish:
        easein 0.3 yalign 0.0
    "His fingers moved toward the hilt of the knife still lodged in my body."
    s "That's too deep... isn't it?"
    s "I went too far... I knew I would go too far."
    show strade close2 sheepish2
    "His other hand tightened around the grip."
    $ stat_health -= 5
    show strade close2 sadistic2
    show effect_bloodsplatter onlayer transient
    "I screamed as he jerked the knife, twisting it slightly." with vpunch
    s "AHH!"
    s "It's too much!"
    s close2 sheepish "I know, I know."
    "What the hell is he talking about?"
    $ stat_sanity -= 10
    "The agony in my leg consumed me. His confusing self-argument was more than I could process."
    $ stat_health -= 1
    "He started to pull the knife out of me."
    "I groaned as the serrated edges of the knife tore at my mutilated flesh."
    "I tried to breathe slowly to adjust to the pain."
    $ stat_health -= 1
    "He kept pulling the knife out, slowly, agonizingly."
    if sanity <= 0 or health <= 0:
        jump healthsanitydeath
    show strade close2 panting
    "He matched his breathing to mine, his breaths growing deeper as well."
    "Finally, the tip of the knife emerged from the bloody pulp."
    show strade close2 relaxed
    "He breathed out a sigh, as if it had come out of his own leg."
    "I remained frozen, worried that any sound or motions would get him going again."
    "Eventually, his breathing relaxed."
    s close2 lookdown "You're bleeding a lot..."
    "His fingers hovered over the wound he created."
    s close2 warm "Too much."
    "His hand balled into a fist, withdrawn in chastity rather than violence."
    hide strade with quickdissolve
    show basement:
        easein 0.1 yalign 0.5
    pause 0.1
    show strade with quickdissolve
    play music suspensestrade fadeout 0.5 fadein 0.5
    "He let out a breath and stood up."
    if meme:
        s rumble "Wagh!" with vpunch
        p "AUGH!"
        show strade laughing
        p "Ugh... Yeah, yeah. You got me."
    else:
        "My body finally released a fraction of the tension it was holding."
    s question "Do you want me to stitch you up?"
    hide screen bar_HP
    hide screen bar_sanity
    menu:
        "\"What!?\"":
            $ talker += 1
            show strade relaxed
            "My mind was racing."
            "Why would he do that? Why is he offering? Is this a trick?"
            jump day1_pushstitches
        "\"Don't touch me!\"":
            $ lover -= 1
            $ fighter += 1
            show strade -question
            "The thought of him with a needle made my skin crawl."
            p "I'm fine! I don't need them!"
            s question "Are you sure?"
            jump day1_pushstitches
        "\"No, please don't...\"":
            $ fighter -= 1
            $ crier += 1
            s "{nw}"
            $ stat_love += 3
            s "No..?"
            s knowing "Are you scared of it hurting? Scared of the needle?"
            hide screen bar_HP
            hide screen bar_sanity
            menu:
                "\"I just don't want you to hurt me anymore...\"":
                    $ talker += 1
                    if talker < -3 and not talker_surprise:
                        $ talker_surprise = True
                        call mercurial_checker from _call_mercurial_checker_1
                        s surprised "Oh..?"
                        s question "I didn't think you'd give me a real answer."
                        $ stat_love += 3
                        s smile "What a beautiful surprise~"
                        s "But still..."
                    else:
                        s neutral "Mmhmm, I'm sure you don't."
                        s "But you know..."
                    $ stat_sanity -= 5
                    s knowing "I {i}am{/i} going to hurt you."
                    s "Stitches or not."
                    jump day1_pushstitches
                "\"The needle...\"":
                    $ needlephobia = True
                    s surprised "Oh?"
                    s question "Scared of a little needle?"
                    "I suddenly had trouble swallowing."
                    "Why did I tell him!?"
                    s shy "In that case... I think I have to."
                    s knowing "We'll face your fear together."
                    jump day1_givestitches
                "Start crying":
                    $ crier += 2
                    show strade surprised
                    "I couldn't hold it in anymore."
                    $ stat_sanity += 10
                    show strade relaxed
                    "I broke down."
                    "What's the difference anyway? What does it matter what I say?"
                    s cry "Feeling a bit aah... overwhelmed..?"
                    $ stat_love += 3
                    s "I am too."
                    "His breath hitched a little as he spoke."
                    s "Let's fix you up then."
                    jump day1_givestitches
        "\"Yes.\"":
            $ fighter -= 1
            $ lover += 1
            $ crier -= 1
            s "{nw}"
            $ stat_love += 3
            s laughing "Ah ha!"
            s question "You know it will hurt, don't you?"
            s relaxed "But you know you need to stop bleeding too."
            s "You're a tough one. Survivor."
            s knowing "Very interesting~"
            s neutral "Well. Let's fix you up then."
            jump day1_givestitches
        "Say nothing":

            $ talker -= 1
            $ crier -= 1
            if talker < -5:
                jump quietdeath
            s "Hm..?"
            s "Did I wear you out?"
            $ stat_love -= 3
            s knowing "That's a shame~"
            s neutral "Well, let's fix you up anyway."
            jump day1_givestitches

label day1_pushstitches:
    s knowing "If you keep bleeding like that, you won't last."
    s "You'll be weak too."
    if fighter > 1:
        s smirk "And I know you want to fight me."
        s "How do you expect to attack me if you can't even lift your arm?"
    else:
        s smirk "Or maybe... you prefer to be helpless, hm?"
        s "Is that less scary?"
    show strade bigsmile
    "He chuckled jovially."
    s question "So, how about it?"
    s knowing "Last chance..."
    hide screen bar_HP
    hide screen bar_sanity
    menu:
        "Accept":
            if fighter > 0:
                p "Fine..."
                p "Just get it over with!"
            elif talker < 0:
                "I grimaced at my options."
                p "..."
                "I reluctantly gave a sharp nod."
            else:
                p "Okay..! Okay..."
                p "I'll take the stitches..."
            s bigsmile "I knew you'd agree!"
            s smile "Let's get to work."
            jump day1_givestitches
        "Refuse":
            if fighter > 0:
                show strade surprised
                p "Stay AWAY from me!"
            elif joker > 2:
                show strade surprised
                p "Why don't you stitch your own mouth shut?"
            elif talker < 0:
                "I shook my head vigorously."
            else:
                p "No..."
                p "I can't..."
            jump day1_noncon

label day1_givestitches:
    hide strade with quickdissolve
    if meme:
        show strade turnedaround meme with quickdissolve
    else:
        show strade turnedaround with quickdissolve
    "He turned to gather a medical kit and bottle from the cabinets behind him."
    show strade medkit with dissolve
    "He sat down and placed the objects on the ground."
    "As he picked through it, I was a bit surprised to see how clean everything looked."
    "Individually wrapped sterile supplies looked so out of place in his bloody fingers."
    "He tore a tiny packet and pulled out a curved needle."
    "Anxious energy flowed through me like a wave."
    "Why is he moving so slowly!?"
    "I tore my gaze away from the needle and found the answer."
    show basement:
        yalign 1.0
    show strade close2:
        yalign 1.0
    with quickdissolve
    show strade close2:
        yalign 1.0
        easein 0.2 yalign 0.0
    show basement:
        easein 0.2 yalign 0.5
    "He was staring at me."
    s close2 knowing "You're sweating."
    if talker > 0:
        "I instinctively examined him in return."
        show strade close2 question
        p "So are you."
    else:
        "I tucked my chin defensively."
    s close2 smile "Heh..."
    show strade close2 lookdown
    "He lowered the needle to my torn up thighs."
    if needlephobia:
        $ stat_sanity -= 15
        "My body instantly reacted and seized."
        "I shot upright and scrambled wildly, twisting against my bonds." with vpunchtiny
        if sanity <= 0 or health <= 0:
            jump healthsanitydeath
        "Panic eclipsed my pain and blotted out all reason."
        show strade close2 sadistic2
        "Suddenly the weight of his body crashed into my leg." with vpunch
        "His free hand clamped down over my other leg."
        s close2 knowing "You really don't like needles, huh?"
        "His voice was lower. Almost growling."
        show strade close2 lookdown
        "I couldn't think."
    else:
        "I twitched reflexively, anticipating pain."
        "He lowered his knee over mine and held down my other leg firmly." with vpunchtiny
        "He brushed the needle over the largest gaping wound."
        "I twitched again, but his body kept mine restrained."
        "He clicked his tongue appreciatively."
    s close2 knowing "This will hurt."
    show strade close2 concentrating
    "Before I could react, the needle shot through my ruined skin."
    "My gasp of surprise devolved into a groan of pain."
    if needlephobia:
        "My body kept trying to jerk free, but his weight kept me still."
    "He pushed the needle through the other side of the wound, eliciting a fresh cry."
    "His concentration didn't waver."
    "He kept moving the needle."
    $ stat_sanity -= 3
    camera:
        truecenter
        easein 0.1 zoom 1.02
    "In."
    "I squirmed."
    camera:
        easein 0.1 zoom 1.00
    $ stat_sanity -= 3
    "Out."
    "I screamed."
    if sanity <= 0 or health <= 0:
        jump healthsanitydeath
    "He was moving faster."
    "I couldn't keep track anymore."
    "Why..."
    "He pulled the strings smoothly and tied them with mechanical precision."
    "Why is he moving so quickly? Is this mercy?"
    "Through waves of pain I tried to concentrate on his face."
    "... No."
    "It's not mercy."
    "This is obsession. He can't stop."
    "I didn't think he could even slow down."
    "I tried to relax as he finished."
    show strade close2 lookdown
    "Eventually he paused, scanning my leg."
    hide strade with quickdissolve
    show basement:
        easein 0.2 yalign 0.8
    pause 0.2
    show mc legs stitches with quickdissolve
    "I finally lowered my gaze and held in a gasp."
    "They're perfect."
    "The length of the cut strings. The distance between stitches."
    "Something about the unwavering uniformity made me uneasy."
    "He was panting and sweating."
    hide mc with dissolve
    show basement:
        easein 0.1 yalign 0.5
    pause 0.1
    show strade close2 chillsmirk:
        yalign 0.0
    with quickdissolve

    s "What do you think, mein liebchen?"

    hide screen bar_HP
    hide screen bar_sanity
    menu:
        "\"They're uh... fine..?\"":
            $ fighter -= 1
            $ lover -= 1
            show strade close2
            "I didn't want to upset him, but I didn't know what to say."
            s close2 smile "Good, good!"
            "He seemed happy enough with my answer anyway."
        "\"They're perfect...\"":
            show strade close2 laugh
            "He let out a genuine laugh."
            "I wasn't sure if he picked up on my incredulous tone."
            show strade close2 warm
            s "{nw}"
            $ stat_love += 5
            s "Well, I had an... inspiring canvas."
        "\"Of my stab wounds!?\"":
            $ joker += 1
            show strade close2
            p "I can't say I feel great about them!"
            show strade close2 laugh
            "He let out a genuine laugh."
            if joker < 2:
                $ joker_surprise = True
                call mercurial_checker from _call_mercurial_checker_2
                s close2 surprised "Was that a joke?"
                $ stat_love += 5
                s close2 warm "I didn't realize you were also funny~"
                s "What a beautiful surprise!"
            else:
                s "{nw}"
                $ stat_love += 5
                s close2 warm "Ah, I can see that~"
                s close2 "Still, we got them looking pretty good, eh?"
            "I refused to dignify that with an answer."
        "\"What did you call me..?\"":

            s close2 question "Oh? \"mein liebchen\"?"

            s close2 warm "It's just a nickname, a cute name."
            hide screen bar_HP
            hide screen bar_sanity
            menu:
                "( Blush ) \"Oh...\"":
                    $ stat_love += 7
                    $ lover += 1
                    "I lost my train of thought."
                    "Why would he call me that..?"
                "\"Okay...\"":
                    s close2 smile "Don't worry, it's nothing bad!"
                    "I nearly shook my head in disbelief."
                    "So he's fine with stabbing me but not name-calling..?"
                "\"Ew! Don't call me that!\"":
                    $ stat_love -= 5
                    $ lover -= 3
                    $ liebchen = False
                    if meme:
                        $ renpy.notify("[[ ! ] Strade will remember that.")
                    s close2 relaxed "Ah ha! My apologies."
                    s "I got a bit excited."
                "\"My name is [player_name].\"":
                    $ lover -= 1
                    $ liebchen = False
                    s close2 "Ah, yes!"
                    s close2 relaxed "My apologies, I understand."
        "Refuse to answer":
            $ stat_love -= 5
            $ talker -= 1
            "I refused to dignify that with a response."
            if talker < -5:
                jump quietdeath
    s close2 knowing "Anyway, we still have one more thing to do."
    "I balked at the idea of any more torture."
    s close2 smile "-Need to clean you up!"
    "I let out a small sigh of relief."
    s close2 warm "It would be no good if you got infected."
    hide strade with quickdissolve
    show basement:
        easein 0.2 yalign 0.8
    pause 0.2
    show mc legs stitches with quickdissolve
    "I looked down at my freshly stitched, bloody thighs."
    "The angry blush of bruising was already spreading out from the wounds."
    "He opened another packet from his medical kit."
    "It had a wipe inside."
    hide mc with dissolve
    show basement:
        easein 0.1 yalign 0.5
    pause 0.1
    show strade close2 knowing:
        yalign 0.0
    with quickdissolve
    s "This will sting a bit."
    "I sucked in a breath, prepared for the worst."
    show strade close2 relaxed
    "Yet he moved fairly gently."
    "He rubbed the wipe over my leg, carefully cleaning the blood."
    "It did sting a bit near the cuts, but certainly not as bad as anything I just endured."
    if lover > 0:
        "I gasped as his hand dipped between my thighs."
        s close2 knowing "There's blood here too!"
        "He seemed to enjoy my reaction."
        show strade close2 relaxed
        "I tried not to think too hard about it."
    else:
        "I stiffened as his hand dipped between my thighs."
        s close2 knowing "You've got blood here too, try to relax."
        show strade close2 relaxed
        "I tried to squirm away from him, but as usual, it was no use."
    s close2 "There!"
    s close2 smile "Mostly clean!"
    "\"Mostly?\""
    "He grabbed the bottle beside the kit."
    s close2 knowing "This will sting a lot."
    "He opened the bottle and immediately poured it over my injuries."
    show strade close2 sadistic2
    $ stat_sanity -= 10
    p "AHH!!!" with vpunchtiny
    "I screamed at the instant, intense burning."
    if sanity <= 0 or health <= 0:
        jump healthsanitydeath
    show strade close2 lookdown
    "I thought it was acid at first, but thankfully, the pain began to subside quickly."
    s close2 "Alcohol."
    s close2 smile "Should be nice and clean now!"
    show strade close2:
        easein_bounce 1.0 yalign 0.8
    show basement:
        easein_bounce 1.0 yalign 0.8
    "I felt my body slumping forward, pulling at the bonds on my wrists."
    "I could hardly feel them."
    s close2 question "Feeling a bit worn out?"
    show strade close2
    "Now that the pain was starting to dull, my head was starting to feel heavy."
    "I couldn't think of a response, but it didn't seem like he was expecting one."
    show strade close2:
        easein 0.2 yalign 0.0
    show basement:
        easein 0.2 yalign 0.5
    pause 0.2
    show strade close slutty with quickdissolve
    "He cupped my face in his hand."
    hide screen bar_HP
    hide screen bar_sanity
    menu:
        "Shake it off":
            $ lover -= 2
            show strade close surprised
            "I sharply shook my head in an attempt to escape his touch."
            show strade close2 smile with quickdissolve
            if sanity < 30:
                "The motion made me dizzy, and I groaned."
            "He withdrew his hand with an amused chuff."
            show strade close2 knowing
        "Ignore it":
            "I was so overwhelmed from the explosive pain just beginning to fade."
            "I barely noticed him."
            show strade close2 knowing with quickdissolve
        "Lean into it":
            $ lover += 1
            $ stat_love += 7
            show strade close blush
            "His hand was rough but warm."
            if sanity < 30:
                "My skin melted into his palm."
                "My mind melted into his mind."
                "Suddenly, my pain was so much further away."
            else:
                "A simple touch, a gentle gesture."
                "I was starving for comfort and I wasn't about to be picky."
            show strade close2 knowing with quickdissolve
    s "I can see why you might be tired after all that!"
    s close2 sheepish "I was a little bit... ah... extreme."
    s close2 smile "But you're very exciting."
    show strade close2
    if sanity < 30:
        "I sank into the buzzing din."
        "His words were background noise."
    else:
        "The buzzing pain was distracting me."
        "What the hell is he talking about..?"
    s "I'm so glad I brought you home."
    s "I feel like I'm getting to know you very well."
    s "And as much as I want to push you to the edge..."
    s close2 knowing "I want to make this last."
    s "So I'll let you rest."
    s close2 warm "We'll have time for all that later."
    hide strade with quickdissolve
    show strade relaxed with quickdissolve
    "He stood up straight in a motion to leave."
    hide screen bar_HP
    hide screen bar_sanity
    menu:
        "\"Don't leave me!\"":
            $ lover += 1
            $ crier += 1
            s "{nw}"
            $ stat_love += 7
            s surprised "Oh~?"
            s smirk "Are you scared to be lonely?"
            "I shrank back into the pole."
            "I couldn't stop my outburst, and I barely understood it."
            s smile "Don't worry, [player_name]."
            s neutral "Just rest, and I'll be back to play with you again."
            s knowing "I promise~"
            stop music fadeout 1.0
            show strade knowing at leaveleft
            hide strade
            "He finally turned to walk away as I wallowed in my pain and embarassment."
        "\"Let me go!\"":
            $ fighter += 1
            $ lover -= 1
            s "{nw}"
            $ stat_love += 3
            s laughing "Haha!"
            s smirk "I can't let you go {i}now{i}."
            s smile "There's still so much to do! So much to learn!"
            s knowing "No... we've barely gotten started."
            stop music fadeout 1.0
            show strade knowing at leaveleft
            hide strade
            "He finally turned to walk away."
        "\"Wait! I still have questions!\"" if talker >= 4:
            $ talker += 1
            $ crier += 1
            show strade surprised
            p "Why are you doing this?{w=1}{nw}" with vpunchtiny
            p "Why would you give me stitches if you're just gonna kill me?{w=0.8}{nw}" with vpunchtiny
            p "If I cooperate, will you let me-{w=0.8}{nw}" with vpunchtiny
            s laughing "Haha!"
            $ stat_love += 8
            s smile "You're very talkative!"
            s smirk "Don't worry."
            s smirk "We'll have time to get to know each other."
            s knowing "I promise~"
            stop music fadeout 1.0
            show strade knowing at leaveleft
            hide strade
            "He walked away and left all my questions unanswered."
        "???" if talker < 4:
            pass
        "Say nothing":
            $ crier -= 1
            stop music fadeout 1.0
            show strade relaxed at leaveleft
            hide strade
            "I let him walk away."
    "The stairs creaked as he thumped casually up to the door."
    jump night1

label day1_noncon:
    $ day1throat = True
    show strade laughing
    "He laughed again."
    s relaxed "Okay, okay."
    s thinking "Let's do... something else, then."
    show strade knife with quickdissolve
    "He thoughtfully examined his knife."
    play music torture1 fadeout 0.5 fadein 0.5
    s knife2 "You can handle a little more, can't you?"
    "{nw}"
    hide strade with quickdissolve
    show basement:
        easein 0.2 yalign 0.4
    pause 0.2
    show strade close knifemouth with quickdissolve
    "He moved up close to me, pushing the knife up to my face."
    "He wasn't waiting for a reply."
    "I flinched away from the blade."
    "His free hand clamped around my jaw, holding my head in place." with vpunchtiny
    s close knifemouth2 "Open your mouth."
    hide screen bar_HP
    hide screen bar_sanity
    menu:
        "Obey him":
            if lover > 2:
                "I parted my lips and opened my mouth for him."
            else:
                "I reluctantly parted my lips and opened my mouth for him."
            "I begged him with my eyes, hoping my compliance would earn me some mercy."
            $ stat_love += 3
            show strade knifemouth deep
            camera:
                truecenter
                easein 1.0 zoom 1.05
            "He slid the knife into my mouth slowly, watching my reaction."
        "Refuse":
            if talker < 2:
                "I held my mouth shut and tried in vain to squirm out of his grip."
            elif fighter > 0:
                p "I'm not fucking-"
            else:
                p "No, please-"
            $ stat_health -= 3
            play sound "audio/sfx_knife_stab.ogg"
            show strade knifemouth deep
            camera:
                truecenter
                easein 0.1 zoom 1.05
            "He turned the knife to the side and shoved it through my lips, ignoring my protest." with vpunchtiny
    "The knife knocked against my teeth, forcing me to open my mouth wider."
    "The taste of my own coppery blood on the knife made my eyes water."
    show strade knifemouth deep2
    "He began to push the tip of the knife further into my mouth."
    "The motion was even, controlled, and incredibly slow."
    "His intense expression betrayed a battle between concentration and excitement."
    "For a moment I was confused at his glacial pace."
    "Until I realized he wasn't going to stop."
    "Panic rose in my chest."
    camera:
        truecenter
        easein 1.0 zoom 1.1
    show strade knifemouth deep
    "He started breathing harder."
    "I understood the game now. This brought him visible satisfaction."
    "I didn't dare try to speak or struggle anymore."
    "The tip pressed further into my mouth, millimeter by millimeter."
    "The edge began to dig into my tongue, as the top of the knife pressed into the roof of my mouth."
    $ stat_health -= 1
    $ stat_sanity -= 5
    "I reflexively swallowed, causing the blade to cut into my flesh."
    "Blood mixed with my saliva, threatening to cause a catastrophic cough or choke."
    "Tears sprang to my eyes as I tried to suppress the urge."
    "All while he kept slipping the knife in further."
    "Until the tip touched the back of my throat."
    $ stat_health -= 2
    $ stat_sanity -= 5
    show strade knifemouth surprised
    "The choke I'd been pushing down exploded, tearing my mouth apart." with vpunchtiny
    "He kept the knife lodged in my throat, almost to the hilt, as I panicked."
    "Blood and spit began to pour out of my mouth with pathetic sounds I couldn't control."
    s knifemouth manic "Is it too much?"
    "His voice was low and breathy."
    "The distraction helped me calm down and stay still."
    "And so, I began to notice that his hand was shaking."
    "His eyes were glistening."

    s knifemouth surprised "What if I just... cut your cheek apart?"
    s knifemouth deep2 "Like a big smile?"
    if crier > 1:
        "Tears were pouring down my cheeks now."
    "I tried to shake my head, ignoring the burning pain of the blade."
    "I tried to beg. I pulled against my bonds."
    s knifemouth surprised "No?"
    show strade knifemouth deep2
    "His trembling hand holding my chin started to slip."
    "I couldn't tell if it was my blood or his sweat."
    s knifemouth thinking "Maybe that's too much..."
    s "Maybe..."
    camera:
        truecenter
        easein 0.1 zoom 1.0
    show strade close surprised
    $ stat_health -= 1
    $ stat_sanity -= 5
    "He quickly pulled the knife straight from my mouth."
    s close manic "That look on your face is making me a little crazy."
    if sanity <= 0 or health <= 0:
        jump healthsanitydeath
    "A little? A little!?"
    camera:
        truecenter
        easein 0.2 zoom 1.2
    show strade knifemouth deep
    "He shoved his thumb into my mangled mouth." with vpunchtiny
    "He pressed down on my tongue, squeezing fresh blood from the wounds."
    hide screen bar_HP
    hide screen bar_sanity
    menu:
        "Bite him":
            $ lover -= 1
            $ fighter += 1
            camera:
                truecenter
                easein 0.1 zoom 1.0
            show strade close worried
            "I bit into him with all the force I could muster." with vpunchtiny
            show strade close thinking
            "He tore his thumb from my mouth and stumbled back with a yelp."
            "I tasted blood, this time maybe not all mine."
            show strade close
            "He took a moment to cradle and examine his thumb before looking back to me."
            "I flinched backward, expecting retaliation."
            show strade close slutty
            "But he chuckled."
            if fighter < 0 and not fighter_surprise:
                $ fighter_surprise = True
                call mercurial_checker from _call_mercurial_checker_3
                $ fighter = 1
                s "So you do have a wild side after all, eh?"
                s "Hah... I do like a surprise."
            else:
                s "Wild one~"
            s close "You got me good!"
            show strade close slutty
            "He seemed to take a moment to even out his breathing."
            s "This is good. I was getting too excited."
            camera:
                linear 5.0 blur 50
            "As he talked, I began to feel dizzy."
            "My adrenaline had gotten me through one more close call."
            scene black with eyedissolve_close
            stop music fadeout 1.0
            "But now that it was subsiding, I started to sink into radio static."
            jump listlessstitches
        "Stay still":

            $ fighter -= 1
            if fighter > 3 and not fighter_surprise:
                $ fighter = 0
                "As much as I wanted to..."
                "I knew it wasn't worth it."
                s knifemouth surprised "Not going to bite?"
                s knifemouth deep2 "I thought you were wilder than that~"
                $ fighter_surprise = True
                call mercurial_checker from _call_mercurial_checker_4
                $ fighter_surprise_positive = False
                s "It seems I've tamed you already!"
                s knifemouth surprised "What a fun surprise!"
            else:
                if lover > 2:
                    "Despite the searing pain, his thumb was sending tingles through my mouth."
                    "With some sense of shock, I realized that I..."
                    "Wanted him to touch me."
                else:
                    "I was too scared to try to hurt him."
                    "I knew it wouldn't be worth it."
            "His prodding thumb wasn't comfortable, but it was certainly better than the knife."
            show strade knifemouth horny
            "He massaged my tongue and pulled my jaw open."
            "I tried to ignore the awkward and humiliating prodding."
            if sex:
                camera:
                    easeout 0.2 zoom 1.0
                s "That's not too much blood..."
                s "You won't choke..."
                "I tried to figure out what he meant by that."
                "I didn't have to wait for an answer."
                hide strade with quickdissolve
                show basement:
                    easein 0.2 rotate 15 yoffset 500
                pause 0.2
                play music torture3 fadeout 0.2 fadein 0.2
                if sexcg:
                    show strade bj bulge with quickdissolve
                    show bar_stomp_1 at bar_bj_1_transform
                    show bar_stomp_2 at bar_bj_2_transform
                else:
                    show black with quickdissolve
                "He stood up and started undoing his belt with bloody fingers."
                "I couldn't help but watch as he unzipped his pants."
                "The straining bulge gave me the impression he'd been hard for a long time."
                if meme:
                    "Oh you WOULD."
                else:
                    "Of course. Of course he's getting off on this..."
                "I knew what was coming. I tried to swallow the blood and pain."
                if meme:
                    play sound "audio/sfx_meme_boing1.ogg"
                if sexcg:
                    show strade bj with quickdissolve
                "I reasoned with myself as he pulled out his cock and pushed his thumb in my mouth again."
                "It's better than the knife, right?"
                "The thumb pried my mouth open and he wasted no time shoving the head inside."
                if meme:
                    hide screen bar_HP
                    hide screen bar_sanity
                    menu:
                        "Continue on":
                            pass
                        "Bite it clean off":
                            stop music
                            scene black with vpunch
                            show effect_bloodsplatter_thick onlayer transient
                            play sound "audio/sfx_memecrunch.ogg"
                            pause 1.0
                            play sound "audio/sfx_impact_thud.ogg"
                            pause 1.0
                            scene basement:
                                yalign 0.9
                                zoom 0.8
                            show strade memedeathpose
                            with Dissolve(2.0)
                            p "Oh damn."
                            p "He died."
                            stop ambient fadeout 0.5
                            scene white with dissolve
                            play music survivalbloody
                            $ deathmessage = "You bit it clean off"
                            jump survive
                "I didn't squirm or try to fight him."
                "\"Maybe this will calm him down?\" Some hysterical part of me was justifying the situation."
                if sexcg:

                    show black with eyedissolve_close
                "His thumb left my mouth and his hands gripped my head roughly."
                "He pushed smoothly into my torn up mouth."
                "He wasn't holding back."
                "I convulsed involuntarily as he filled my throat."
                "Stretching my abused skin and reigniting my wounds."
                "He groaned with animalistic satisfaction."
                "I just have to survive this."
                "He pulled away, not nearly enough, then pushed himself all the way back in."
                "I retched uselessly and blood trickled from my lips."
                "He moaned and began to thrust lazily, holding my head in place with an iron grip."
                "It was too much..."
                "But I remembered the knife."
                if lover > 0:
                    "I tried to focus on anything remotely tolerable."
                    "The smell of musk and sweat wasn't as terrible as I might have expected."
                    "And something about the sounds he was making..."
                else:
                    "I tried not to focus on the pain or the revolting invasion in my mouth."


                "A particularily brutal thrust knocked the thoughts out of my head." with hpunch
                "There was only the rhythm and tearing, the explosive pain threatening to shred what was left of my mind."


                "A gutteral noise above me beckoned my mind back to my body."
                "My throat was finally vacated, but my mind didn't answer the call."
                "My face was wet. Cold."
                $ stat_sanity -= 10
                stop music fadeout 1.0
                "He was probably talking to me, but I didn't hear him."
                if sanity <= 0 or health <= 0:
                    jump healthsanitydeath
                jump listlessstitches
            else:
                "He withdrew his thumb and smeared blood across my cheek."
                s "You look... a bit desperate..."
                "I clenched my jaw."
                "Of course I did! Hasn't he done enough!?"
                s close manic "Just a bit more."
                "I froze, wondering for half of an insane second if he could hear me think."
                "His hands returned to my face."
                "One cradled my jaw and covered my mouth."
                show strade close deep2
                play music torture3 fadeout 0.2 fadein 0.2
                "Then the other pinched my nose shut."
                camera:
                    linear 0.1 zoom 1.25
                    linear 0.1 zoom 1.2
                "I immediately panicked and thrashed against him." with hpunchtiny
                "But my hands were tied and I was exhausted."
                camera:
                    linear 5.0 blur 30
                "His hands remained glued to my face, cutting off my air."
                "I twitched and bucked to no avail."
                "Why!? What does he want!?"
                show strade close horny
                "My mind and lungs were screaming."
                $ stat_sanity -= 10
                "The look of satisfaction on his face was making me feel sick with insanity."
                if sanity <= 0 or health <= 0:
                    jump healthsanitydeath
                "There was a voice in my head telling me to calm down, to stop wasting what little oxygen I had."
                "But it was a whisper against the roar of my instincts."
                "I kept thrashing." with vpunch
                "But I knew I was getting weaker."
                camera:
                    linear 2.0 blur 50
                show black:
                    alpha 0
                    linear 5.0 alpha 1.0
                "Why..."
                "My motions were slowing down."
                "His fingers were as tight as steel."
                "My thrashing had become gentle nudges." with hpunchtiny
                "My lungs convulsed as the air inside them turned to poison."
                "I had no conscious thoughts left."
                "Only the automatic, desperate motions of a body trying not to die."
                $ store_sanity = sanity
                $ stat_sanity -= 100
                "A fish still flapping its tail with gills full of mud."
                pause 3.0
                camera:
                    linear 1.0 blur 0 zoom 1.0
                hide black with eyedissolve_open
                show strade close manic
                "Air, laced with drops of blood and sharp as knives, filled my lungs."
                "I coughed and retched as life returned to me." with vpunchtiny
                $ stat_sanity += store_sanity
                "Eventually my breathing evened out."
                scene black with eyedissolve_close
                stop music fadeout 1.0
                "I could hear him talking, but I wasn't listening."
                jump listlessstitches

label listlessstitches:
    "I collapsed into an aching heap against the pole."
    "I couldn't move or think anymore."
    "I was only vaguely aware of fingers snapping near my head."
    camera:
        blur 0
    scene basement
    show strade question
    with eyedissolve_open
    play music suspensestrade fadein 0.5
    s "So how about those stitches?"
    "I couldn't muster the strength to fight, or even answer."
    camera:
        linear 1.0 blur 30
        linear 3.0 blur 0
    "I could barely keep my eyes open."
    s smile "I'll take that as a \"Yes, please!\""
    "He chuckled."
    if meme:
        show strade turnedaround meme with quickdissolve
    else:
        show strade turnedaround with quickdissolve
    "He moved around the room."
    show black with eyedissolve_close
    "I wasn't paying much attention."
    show strade medkit
    hide black with eyedissolve_open
    "I glimpsed a medical pack."
    "A needle."
    p "Uhgnn..."
    show basement:
        yalign 1.0
    show strade close2:
        yalign 1.0
    with quickdissolve
    show strade close2:
        yalign 1.0
        easein 0.2 yalign 0.0
    show basement:
        easein 0.2 yalign 0.5
    s "Heh..."
    show strade close2 lookdown
    "I felt the sting of the needle on my torn up thighs."
    "I barely reacted."
    camera:
        linear 1.0 blur 30
        linear 3.0 blur 0
    "I started to drift in and out of consciousness as he sewed my wounds."
    "Part of me was thankful I was barely aware of it."
    "The pain was all blurring together into a meaningless buzz."
    show basement:
        easeout 5.0 yalign 0.8
    show strade close2 concentrating:
        easeout 5.0 yalign 1.0
    "My drooping head still allowed me to see what he was doing."
    "I had no panic left to be afraid."
    hide strade with quickdissolve
    show basement:
        easein 0.2 yalign 0.8
    pause 0.2
    show mc legs stitches with quickdissolve
    "Though I was faintly surprised that he seemed to be doing a very good job."
    "From what I could see, the stitches looked perfect."
    scene black with eyedissolve_close
    stop music fadeout 3.0
    "I started to drift off."
    "A splash of pain nearly brought me back, but it faded immediately."
    "I finally sunk down into a comforting void."
    scene pitchblack with quickdissolve
    stop ambient fadeout 0.5
    "Of nothing at all."
    pause 3.0
    scene basement dark with eyedissolve_open
    play ambient basement fadein 0.5
    play music basementmusic fadein 1.0
    "Huh?"
    "How long was I out?"
    "I shook my head as I started to remember what happened, willing myself to ignore it."
    jump night1listless

label night1:
    $ save_name = "Night One - " + player_name
    show basement dark
    play sound "audio/sfx_door_close.ogg"
    play music basementmusic fadein 1.0
    "With a heavy thud, I knew I was alone again."
    if sanity <= 30:
        camera:
            linear 0.2 blur 30
            linear 2.0 blur 0
        p "Ugh..."
        "My head was swimming. I couldn't concentrate."
        "Every little sound seemed to pierce my skull."
    else:
        "I let out a sigh."
        "For a while I could hear footsteps, but eventually, only silence remained with me."
    label night1listless:
    "The pain in my legs was a dull throb."
    "I tried to consider my options."
    hide screen bar_HP
    hide screen bar_sanity
    $ renpy.choice_for_skipping()
    $ _skipping = False
    window hide
    show pitchblack
    show basement dark onlayer farback
    show renscare_idle onlayer farback:
        xoffset -703
        yoffset -254
    show screen renscare_button
    if meme:
        show spider_idle onlayer farback:
            xoffset 1000
            yoffset 1000
        show screen spider_button
    show screen basement_rest(night=1)
    show screen basement_struggle(struggleattempt=0, night=1)
    $ renpy.pause(hard=True)

label night1_rest:
    $ _skipping = True
    hide pitchblack
    hide renscare_idle onlayer farback
    hide spider_idle onlayer farback
    hide basement dark onlayer farback
    hide screen basement_struggle
    hide screen basement_struggle_anim
    show basement dark:
        yalign 0.8
        easein_bounce 0.5 yalign 0.9
    pause 0.5
    $ fighter -= 1
    "I let my head fall forward."
    "I don't have the energy to struggle right now."
    "If I want a chance of getting out of this..."
    "I'll need my strength."
    scene black with eyedissolve_close
    stop music fadeout 1.0
    "As I closed my eyes, I was haunted by echoes of his laugh."
    "I pushed them from my mind."
    "Eventually, the pain began to fade too."
    stop ambient fadeout 0.5
    show pitchblack onlayer screens zorder 200 with quickdissolve
    pause 2.0
    hide pitchblack onlayer screens with quickdissolve
    $ stat_health += 10
    $ stat_sanity += 50
    jump day2

label night1_unbound:
    $ _skipping = True
    hide pitchblack
    hide renscare_idle onlayer farback
    hide spider_idle onlayer farback
    hide basement dark onlayer farback
    hide screen basement_struggle
    hide screen basement_struggle_anim
    show basement dark:
        yalign 0.2
        easein_bounce 0.5 yalign 0.5
    pause 0.5
    $ bound = False
    "Suddenly, one of my hands popped out of the tape." with vpunch
    "I froze, not quite believing I was free."
    if talker > 4:
        p "WOAH!"
        "I clamped a newly freed hand over my mouth."
    "It... worked?"
    "My heart started racing."
    "What do I do now? I didn't think I'd get this far."
    show basement dark:
        easein_bounce 1.0 yalign 0.4
    "I leaned against the pole and shakily got to my feet, wincing as my stitches protested."
    label night1_search:
    hide screen bar_HP
    hide screen bar_sanity
    window hide
    $ renpy.choice_for_skipping()
    $ _skipping = False
    show pitchblack
    show basement dark onlayer farback
    show screen basement_search(night=1)
    show screen basement_rest(night=1)
    if knife:
        show screen knifeattack(result="ambush",placement="top")
    $ renpy.pause(hard=True)

label night1_search_food:
    $ _skipping = True
    hide pitchblack
    hide basement dark onlayer farback
    show basement dark:
        xalign 0.7 yalign 0.6
        easein 0.5 xalign 0.85 yalign 0.75
    pause 0.5
    show basement dark:
        xalign 0.85
        yalign 0.75
    $ nightsearch_food = False
    "I looked around and found a mini fridge."
    play sound "audio/sfx_fridge_open.ogg"
    show openfridge
    "I popped it open and found a single cheap beer and a roast beef sandwich in a plastic bag."
    if talker > 4:
        p "Of course it would be beer."
        p "I guess I can't be that picky though..."
    "Just the sight of the food made my stomach rumble viciously."
    "Fear might have been masking it before but..."
    "I was starving."
    hide screen bar_HP
    hide screen bar_sanity
    menu:
        "Eat it":
            $ sandwich = False
            $ sandwich_fridge = True
            "I grabbed the sandwich and tore the package open."
            if day1throat:
                "I stuffed it into my mouth and then hissed in pain."
                "My tongue..."
                "I was too hungry to stop though."
                "I carefully bit pieces of the sandwich and swallowed them, trying not to use my tongue."
                "The beer burned my injury as well, but I was too thirsty to leave it."
            else:
                "I stuffed it into my mouth and practically moaned into it."
                "My ravenous hunger drove me to take huge bites."
                "After nearly choking, I pulled out the beer and cracked it open before immediately chugging it."
                "Relief washed over me as the liquid helped the sandwich go down."
                "I didn't care about the taste."
                "I was far too hungry and thirsty."
            "I finished every bit of the sandwich and every drop of the beer."
            $ stat_health += 5
            $ stat_sanity += 20
            "I took a moment just to bask in the sensation of fullness after so long."
            "Eventually, I gathered the strength to leave the afterglow of my meal."
            "I placed the bag and empty can back in the fridge where I found them."
            play sound "audio/sfx_fridge_close.ogg"
            hide openfridge
            "Then I closed the fridge and sighed."
            "That's {i}a lot{/i} better."
            jump night1_search
        "Leave it":
            "My hands were shaking."
            play sound "audio/sfx_fridge_close.ogg"
            hide openfridge
            if crier > 1:
                "I closed the fridge and stifled a sob that tried to rise."
            else:
                "I closed the fridge and sighed."
            "I can't."
            "Imagining him finding out was more than I could take."
            jump night1_search

label night1_search_cabinet_1:
    $ _skipping = True
    hide pitchblack
    hide basement dark onlayer farback
    show basement dark:
        xalign 0.5
        yalign 0.6
        easein 0.5 xalign 0.45 yalign 0.7
    pause 0.5
    show basement dark:
        xalign 0.45
        yalign 0.7
    $ nightsearch_cabinet_1 = False
    play sound "audio/sfx_cupboard_open.ogg"
    show opensinkcabinet
    "I limped over to the cabinet under the sink and opened it."
    "I dug through tape, nails, screws..."
    if meme:
        "And... some kind of cat girl anime figurine?"
        "Her cheerful face made me relax for a moment-"
        "Until I noticed a dried liquid all over her."
        p "Eugh!"
        "I dropped her back in the cabinent."
    else:
        if sanity < 30:
            "I chuckled at the sight of them for some reason."
        else:
            "I huffed in annoyance."
    play sound "audio/sfx_cupboard_close.ogg"
    hide opensinkcabinet
    "Nothing useful."
    jump night1_search
label night1_search_cabinet_2:
    $ _skipping = True
    hide pitchblack
    hide basement dark onlayer farback
    show basement dark:
        xalign 0.4
        yalign 0.4
        easein 0.5 xalign 0.35 yalign 0.35
    pause 0.5
    show basement dark:
        xalign 0.35
        yalign 0.35
    $ nightsearch_cabinet_2 = False
    play sound "audio/sfx_cupboard_open.ogg"
    show opencabinet
    "Rags... jugs of cleaners..."
    "Attachments for power tools."
    "I desperately swept my hands over the shelves, hoping for anything useful."
    "They caught on something plastic."
    "I carefully pulled the small card out of the cabinet."
    "It was a driver's license."
    "But it definitely wasn't Strade's."
    "It was a middle aged looking guy, balding on the top."
    "Why..."
    "My throat constricted as I realized..."
    "This man is probably dead."
    "He... was probably down here."
    "Just like me."
    $ stat_sanity -= 10
    if sanity <= 0:
        "Like me... like me... like me..."
        "The card slipped through my fingers and to the floor."
        "My heart wouldn't stop pounding."
        play sound "audio/sfx_cupboard_close.ogg"
        hide opencabinet
        "I steadied myself against the counter, but hissing static took over my ears." with vpunchtiny
        "I struggled to maintain my consciousness."
        "But I failed."
        show basement dark:
            easein 0.5 yalign 1.0
        stop music fadeout 0.5
        stop ambient fadeout 0.5
        show pitchblack onlayer screens zorder 200 with quickdissolve
        pause 2.0
        show basement -dark
        hide pitchblack onlayer screens with quickdissolve
        jump nightsanitydeath
    play sound "audio/sfx_cupboard_close.ogg"
    hide opencabinet
    "I hastily put it back in the cabinet and closed it."
    "And I tried to forget about it."
    jump night1_search
label night1_search_cabinet_3:
    $ _skipping = True
    hide pitchblack
    hide basement dark onlayer farback
    show basement dark:
        xalign 0.53
        yalign 0.53
        easein 0.5 xalign 0.55 yalign 0.6
    pause 0.5
    show basement dark:
        xalign 0.55
        yalign 0.6
    $ nightsearch_cabinet_3 = False
    play sound "audio/sfx_drawer_open.ogg"
    show opendrawer1
    "Plastic cutlery..."
    "Bottle opener..."
    "And-"
    "A bag of zip ties. Memories of the bar rushed to my head unbidden."
    play sound "audio/sfx_drawer_close.ogg"
    hide opendrawer1
    "I pushed the drawer closed as if to shut them out."
    "Those aren't going to help me right now."
    jump night1_search
label night1_search_cabinet_4:
    $ _skipping = True
    hide pitchblack
    hide basement dark onlayer farback
    show basement dark:
        xalign 0.56
        yalign 0.53
        easein 0.5 xalign 0.6 yalign 0.6
    pause 0.5
    show basement dark:
        xalign 0.6
        yalign 0.6
    $ nightsearch_weapon = False
    play sound "audio/sfx_drawer_open.ogg"
    show opendrawer2
    "Rows of various wrenches..."
    "As I was considering their possibility as a weapon, a glint of metal caught my eye."
    "Near the back of the drawer-"
    play sound "audio/sfx_rummage.ogg"
    "A knife!"
    "I pulled it out as my heart started pounding."
    hide screen bar_HP
    hide screen bar_sanity
    menu:
        "Take the knife":
            $ knife = True
            if talker > 4:
                p "Oh yeah. {i}Now we're talking{/i}."
            else:
                "Oh yeah. {i}This is what I was looking for{/i}."
            play sound "audio/sfx_drawer_close.ogg"
            hide opendrawer2
            "I gripped the knife and closed the drawer."
        "Leave the knife":
            "Maybe I shouldn't..."
            "Who knows what he'd do to me if he found out I had it."
            play sound "audio/sfx_drawer_close.ogg"
            hide opendrawer2
            "I sighed and closed the drawer."
    jump night1_search

label night1_search_leave:
    $ _skipping = True
    hide pitchblack
    hide basement dark onlayer farback
    show basement dark:
        xalign 0.25
        yalign 0.5
        easein 0.5 xalign 0.1 yalign 0.4
    pause 0.5
    if knife:
        "Well, no time like the present."
        "I can't wait around. I need to take the fight to him."
    else:
        "I can't just stay down here."
        "I have to try to escape."
    scene black with dissolve
    play sound "audio/sfx_stair_creak.ogg"
    "I took my first step on the stairs and paused."
    "I gulped and evened out my breathing."
    "I can do this."
    "I carefully climbed up the steps, gently. Slowly."
    "I doubt anyone could hear a creak through that door, but..."
    "I moved carefully anyway."
    "Soon, too soon, I met the heavy door."
    $ lockdiscovered = True
    "I saw a handle and... a sliding lock?"
    "Why would it lock from the inside..?"
    "I shook my head."
    "That doesn't matter."
    play sound "audio/sfx_door_open.ogg"
    "I reached for the handle and twisted."
    stop music fadeout 0.5
    scene stairs:
        yalign 1.0
    show strade stairs:
        xcenter 0.5
        yoffset 0
        yalign 1.0
    with Fade(0.1, 0.0, 0.5, color="#fff")
    pause 0.5
    show stairs:
        easeout_expo 1.0 yalign 0.0
    show strade stairs:
        easeout_expo 1.0 yoffset 1200
    pause 1.0
    if meme:
        play sound "audio/sfx_stairfall_2.ogg"
        show black with vpunch
        pause 4.8
        play sound "audio/sfx_stairfall_3.ogg"
        show black with vpunch
        pause 2.4
        play sound "audio/sfx_stairfall_2.ogg"
        show black with vpunch
        pause 1.0
        play sound "<from 1.0>audio/sfx_stairfall_3.ogg"
        show black with vpunch
        pause 1.0
        $ stat_health -= 20
    else:
        play sound "audio/sfx_stairfall.ogg"
        show black with vpunch
        pause 0.2
        show black with vpunch
        pause 0.5
        $ stat_health -= 20
    play sound "audio/sfx_impact_bone.ogg"
    show black with vpunchhard
    pause 2.0
    "I couldn't breathe."
    if health <= 0:
        jump alternatehealthdeath
    "Panic and darkness closed my throat as I desperately tried to suck in a gulp of air."
    hide strade

    s stairs "Oh, {i}scheiße!{/i}"

    "Agony finally started to creep into my already overwhelmed senses."
    "The hurried thumping down the stairs barely registered against my desperation."
    scene basement dark:
        yalign 0.0
    show strade stairfall:
        yalign 0.0
    with eyedissolve_open
    play music suspensenight fadein 0.5
    "Finally, I was able to take in a breath."
    $ stat_sanity -= 5
    "Oxygen carried the screaming message of every muted nerve to my brain."
    if sanity <= 0:
        "I struggled to maintain my consciousness."
        "But I failed."
        stop music fadeout 0.5
        stop ambient fadeout 0.5
        show pitchblack onlayer screens zorder 200 with quickdissolve
        pause 2.0
        show basement -dark
        hide pitchblack onlayer screens with quickdissolve
        jump nightsanitydeath
    "A broken wail escaped my body."
    s "[player_name]..."
    s "What were you up to?"
    if knife:
        $ fighter += 2
        "I instinctively searched for the knife."
        "It was on the floor, uselessly out of reach."
        s stairfall sideeye "Ah."
        "With a pang of terror, I realized he saw the knife too."
        s stairfall pity "So you got loose... and you were thinking to come and get me upstairs?"
        show strade stairfall laugh
        "He suddenly laughed."
        if fighter <= 0 and not fighter_surprise:
            $ fighter_surprise = True
            call mercurial_checker from _call_mercurial_checker_5
            $ fighter = 2
            s stairfall surprise "I really didn't expect that from you!"
            if player_name.lower() == "lawrence":
                s "You've been so soft and gentle, like a little deer~"
            else:
                s "You've been so soft and gentle, like a little rabbit~"
            s stairfall laugh "But you've got surprising fangs too, eh?"
        else:
            s stairfall surprise "That's brave!"
        s stairfall pity "I should have been more careful. You really might have killed me."
    else:
        $ fighter += 1
        show strade stairfall sideeye
        "He studied my gasping broken body."
        s stairfall pity "So you got loose... and you were thinking of escaping?"
        show strade stairfall laugh
        "He suddenly laughed."
        if fighter <= -1 and not fighter_surprise:
            $ fighter_surprise = True
            call mercurial_checker from _call_mercurial_checker_6
            $ fighter = 1
            s stairfall surprise "I really didn't expect that from you!"
            s "You've been so soft and scared~"
            s stairfall laugh "But you have some surprising bravery, eh?"
        else:
            s stairfall surprise "That's brave!"
        s stairfall pity "I should have been more careful. You might have really gotten out!"
    s stairfall lookdown "But look at you now."
    "I didn't want to look."
    "The pain was blinding. I didn't want to see."
    s "That's {i}obviously{/i} broken."
    $ stat_sanity -= 5
    show basement dark:
        easein 0.2 yalign 0.1
    show strade stairfall lookdown:
        easein 0.2 yalign 1.0 xalign 1.0
    "I glanced down, and immediately lurched at the sight."
    "Aside from the unnatural angle, I could also see what looked like my bone."
    "I felt lightheaded."
    if sanity <= 0:
        "I struggled to maintain my consciousness."
        "But I failed."
        stop music fadeout 0.5
        stop ambient fadeout 0.5
        show pitchblack onlayer screens zorder 200 with quickdissolve
        pause 2.0
        show basement -dark
        hide pitchblack onlayer screens with quickdissolve
        jump nightsanitydeath
    show basement dark:
        easein 0.2 yalign 0.0
    show strade stairfall lookdown:
        easein 0.2 yalign 0.0 xalign 0.0
    s stairfall pity "How do you feel? Broken anywhere else?"
    hide screen bar_HP
    hide screen bar_sanity
    menu:
        "Answer calmly":
            $ fighter -= 1
            $ crier -= 1
            show strade stairfall watching
            "I winced as I bent my arms, testing them."
            p "I... ahh... I don't think so."
            p "It's just... just..."
            "I couldn't even seem to talk about my leg."
            if crier >= 3 and not crier_surprise:
                $ crier_surprise = True
                call mercurial_checker from _call_mercurial_checker_7
                $ crier_surprise_positive = False
                s stairfall surprise "I'm surprised you aren't crying!"
                s stairfall laugh "Too much shock dried up your tears, eh?"
        "Answer angrily":
            $ fighter += 1
            show strade stairfall surprise
            p "How do you think I feel!?"
            show strade stairfall watching
            p "My bone is sticking out!"
            p "And what do you fucking care anyway!?"
            p "You're just gonna kill me!"
            show strade stairfall surprise
            p "Just {size=30}GET IT OVER WITH ALREADY!{/size}" with vpunchtiny
            s stairfall laugh "Haha!"
            $ stat_love += 5
            s stairfall pity "You still have energy to yell, that's good!"
        "Answer miserably":
            $ fighter -= 1
            $ crier += 1
            show strade stairfall watching
            "I could barely understand what he was saying."
            p "I don't know..?"
            show strade stairfall crying
            p "I... I uh..."
            $ stat_love += 5
            "I could barely get words out between the tears and gasps of pain."
            s "Ah... Stop..."
            s "You're gonna make me-"
            show strade stairfall relief
            "He took a few deep shaky breaths."
            "The bizarre display actually took my mind off the pain a little."
            show strade stairfall sideeye
            s "Anyway..."
        "Don't answer":
            $ talker -= 1
            show strade stairfall watching
            "I hardly listened to him."
            "I clenched my jaw and tried to block out the pain."
            s stairfall pity "Can't talk, huh?"
    s stairfall lookdown "Hmmm."
    s "Well, I can't leave you like that."
    "My breath caught in my throat."
    "The thought of him doing anything to me was too much."
    s stairfall pity "Need to set it at least. Wrap it."
    show basement dark:
        easein 0.2 yalign 0.1
    show strade stairfall lookdown:
        easein 0.2 yalign 1.0 xalign 1.0
    show strade stairfall nostrade with quickdissolve
    "He got up and left me twisted on the floor."
    "I tried to make sense of the situation as I heard him rifle through drawers."
    show black with eyedissolve_close
    "Why isn't he hurting me?"
    "Why isn't he angry?"
    "And why would he even bother setting my bone-"
    "I froze."
    "Setting my bone... He's gonna..."
    "My stomach flipped."
    hide black
    show strade stairfall pity
    with eyedissolve_open
    show basement dark:
        easein 0.2 yalign 0.0
    show strade stairfall pity:
        easein 0.2 yalign 0.0 xalign 0.0
    s "I'm sorry I didn't catch you up there."
    p "W-what?"
    s stairfall sideeye "I was so shocked to see you on the stairs... I didn't think to grab you."
    s stairfall pity "Before you fell."
    hide screen bar_HP
    hide screen bar_sanity
    menu:
        "\"You're {i}sorry? {/i} You stabbed me in the leg!\"":
            $ fighter += 1
            s stairfall laugh "Haha!"
            s stairfall pity "That was on purpose."
            s stairfall sideeye "This was... an accident."
            s stairfall pity "I should have tied you better, too."
        "\"It's okay...\"":
            $ fighter -= 1
            $ lover += 1
            $ crier += 1
            "I replied to him softly, quietly."
            if fighter > 2 and not fighter_surprise:
                $ fighter = 0
                $ fighter_surprise = True
                call mercurial_checker from _call_mercurial_checker_8
                $ fighter_surprise_positive = False
                s stairfall surprise "Huh!?"
                s "Did you hurt your head?"
                s stairfall sideeye "You've been ready to rip out my throat so far..."
                s stairfall surprise "This is a surprise!"
                s stairfall pity "You must be in shock."
                s "Don't worry. We'll get you fixed quickly."
            else:
                s stairfall surprise "Really?"
                s stairfall pity "You must be in shock."
                $ stat_love += 8
                s stairfall blush "Or maybe... you're just very very sweet."
        "\"Just get this over with...\"":
            $ crier -= 1
            s stairfall laugh "Haha!"
            s stairfall pity "You're right. Let's get you fixed up."
        "\"The hell are you sorry for? I was trying to kill you.\"" if knife:
            $ talker += 1
            $ joker += 1
            if talker < -2 and not talker_surprise:
                $ talker_surprise = True
                call mercurial_checker from _call_mercurial_checker_9
                $ talker = 0
                show strade stairfall laugh
                "He burst out laughing."
                s stairfall surprise "So honest!"
                s stairfall pity "You surprise me~"
            else:
                s stairfall laugh "Haha!"
                s stairfall pity "Of course you were. That's only natural."
            s stairfall sideeye "Still... I have no interest in breaking you like this."
            s "This was an accident."
        "???" if not knife:
            pass
        "Stay silent":
            $ crier -= 1
            $ talker -= 1
            pass
    camera:
        truecenter
        easein 0.5 zoom 1.1
    play music torturenight1 fadeout 0.2 fadein 0.2
    s stairfall sadistic "Now hold still."
    $ stat_health -= 1
    $ stat_sanity -= 5
    show strade stairfall sadistic2
    "I screamed as his hands clamped around my broken leg." with vpunchtiny
    "I finally noticed the look in his eye. The sweat on his forehead."
    $ stat_health -= 1
    $ stat_sanity -= 5
    play sound "audio/sfx_bone_crunch.ogg"
    show black with vpunch
    if sanity <= 0:
        "I struggled to maintain my consciousness."
        "But I failed."
        stop music fadeout 0.5
        stop ambient fadeout 0.5
        show pitchblack onlayer screens zorder 200 with quickdissolve
        pause 2.0
        show basement -dark
        hide pitchblack onlayer screens with quickdissolve
        jump nightsanitydeath
    p "{size=30}AHHHHHHHHH!{/size}"
    camera:
        truecenter
        easein 0.5 zoom 1.0
    hide black
    play music suspensenight fadeout 0.2 fadein 0.2
    show strade stairfall blush
    with Dissolve(2.0)
    "My scream eventually faded, and all that was left was our panting."
    "His fingers trailed around my mangled leg."
    camera:
        linear 1.0 blur 30
        linear 5.0 blur 0
    "My arms slid and my head fell to the floor." with vpunchtiny
    "The part of my mind warning me about his threatening touch was starting to fade."
    s stairfall pity "Are you passing out, [player_name]?"
    show strade stairfall lookdown
    "His fingers twitched over my skin."
    s stairfall sideeye "{size=15}Ah... I can't get excited...{/size}"
    show black:
        alpha 0.0
        linear 5.0 alpha 1.0
    show strade stairfall lookdown
    "The lightheaded feeling was coming back."
    "This time I was thankful for it."
    $ stat_health += 5
    "I vaguely felt him wrapping my leg in something."
    "I couldn't lift my head anymore."
    "I let my consciousness and my pain slip away."
    $ knife = False
    $ bound = True
    $ brokenleg = True
    stop music fadeout 0.5
    stop ambient fadeout 0.5
    scene black with eyedissolve_close
    show pitchblack onlayer screens zorder 200 with quickdissolve
    pause 2.0
    hide pitchblack onlayer screens with quickdissolve
    $ stat_health += 10
    $ stat_sanity += 30
    jump day2

label night1_search_rest:
    $ _skipping = True
    hide pitchblack
    hide basement dark onlayer farback
    show basement dark:
        yalign 0.8
        easein_bounce 0.5 yalign 0.9
    pause 0.5
    "I returned to the pole and leaned against it with a sigh."
    "I've done all I can."
    "Now I need some rest."
    show basement dark:
        easeout_bounce 1.0 yalign 0.5
    "I slid down until I was in my original position."
    "I considered the discarded duct tape on the floor."
    "I'd better put this back over my wrists."
    "A plan started to form in my mind."
    "It's loose enough now... I should be able to get out if I need to."
    if knife:
        "I shuffled the knife under my thighs to hide it."
        "I just have to wait for the right time..."
        "When his guard is down."
        "And then..."
        if fighter > 2:
            "Visions of his blood splattered on the floor brought a grin to my tired face."
        else:
            "I gulped."
            "I just have to do it."
    "I pulled the loose tape back over my wrists and sat, looking exactly how he left me."
    "Then, finally, I let my head droop."
    stop music fadeout 0.5
    stop ambient fadeout 0.5
    scene black with eyedissolve_close
    show pitchblack onlayer screens zorder 200 with quickdissolve
    pause 2.0
    hide pitchblack onlayer screens with quickdissolve
    $ stat_health += 10
    $ stat_sanity += 30
    jump day2

label night1_search_ambush:
    $ _skipping = True
    hide pitchblack
    hide basement dark onlayer farback
    show basement dark:
        yalign 0.4
        easein 0.5 yalign 0.5
    pause 0.5
    "I flipped the knife over in my hand as I started thinking."
    "If I stay down here, he's bound to come back down eventually."
    "I have to catch him off-guard..."
    "But it could be hours. Maybe longer."
    "I can't just stand here."
    "I can't fall asleep either..."
    "A terrifying idea surfaced in my mind."
    if night1yelled:
        "What if I yelled for him again?"
        "I tilted the knife, studying my dark reflection."
        "Would he still come?"
    else:
        "What if I call him?"
        "I tilted the knife, studying my dark reflection."
        "What would make him come down?"
    "I tried to remember anything useful from our 'session'."
    "He kept getting excited... when I was in pain."
    "That's it. I know what to do."
    "I found a spot out of view from the staircase to wait."
    "I took a deep breath and recited my lines in my head."
    "Okay."
    "I wiped the sweat off my hands and gripped the handle of the blade."
    "It's now or never."
    p "aaa-AHHHH!"
    p "{size=30}It hurts!!! S-STRADE!{/size}"
    "I laced my voice with as much fear and panic as I could."
    "It wasn't exactly hard."
    show basement dark:
        easein 0.5 yalign 0.4 xalign 0.4
    play sound "audio/sfx_door_open.ogg"
    "Thumps upstairs became a sliding deadlock and the creak of a heavy door."
    "Yes!"
    if meme:
        "Strade breasted boobily down the stairs."
    else:
        "He came bounding down the stairs."
    if fighter > 0:
        "I shifted into a fighting stance quickly- it worked better than I expected."
    else:
        "I tried to prepare myself, pushing down my lack of confidence."
    "He turned the corner and-"
    stop music fadeout 0.2
    scene black with vpunchtiny
    pause 1.0
    play music torturenight1 fadein 0.2
    show basement dark:
        alpha 0.0
        xalign 0.0
        linear 2.0 alpha 1.0
    show strade night1 ambush:
        truecenter
        zoom 1.2
        easein 0.1 zoom 1.0
    with dissolve
    show bar_stomp_1 behind strade at bar_ambush_1_transform
    show bar_stomp_2 behind strade at bar_ambush_2_transform
    "My aim was true, but my thrust was halted by his grip."
    "It was suddenly my muscle against his."
    "I put every ounce of my desperation, my will to survive, behind my knife."
    "But the element of surprise was gone."
    "And my condition limited my strength."

    scene pitchblack with vpunchhard
    scene night1 wallstab with eyedissolve_open
    play music torturenight2 fadeout 0.2 fadein 0.2
    play sound "audio/sfx_impact_thud.ogg"
    "One pivot, one slip, and I was slammed against the wall."
    "The wind was knocked out of me."
    "Time seemed to slow as I was stunned."
    "The knife was wrestled from my grip."
    "The potential of my reality flipped."
    "For a single endless moment, my ground crumbled. My sky fell."
    $ stat_health -= 50
    $ stat_sanity -= 50
    play sound "audio/sfx_knife_stab.ogg"
    "And then the knife plunged into my back." with vpunchtiny
    $ stat_health -= 50
    $ stat_sanity -= 50
    play sound "audio/sfx_knife_stab_repeated.ogg"
    queue sound "audio/sfx_knife_drop.ogg"
    "It left and stabbed me twice more before finally being tossed to the floor." with vpunchtiny
    play music torturenight1 fadeout 0.2 fadein 0.2
    s night stab "Oh... no."
    "His body pressed against mine."
    p "Hck... H..."
    "I tried to move, breathe, gasp. But I couldn't."
    "His hands crept onto my body and clung to my sides."
    "The pressure, and his body, were smothering me."
    "I tried again and again to take a single breath."
    "The bristles of his stubble pressed against my face."
    "He closed in all around me."
    "Suffocating..."
    show effect_bloodsplatter onlayer transient
    "I lurched with a cough, spilling blood from my mouth." with vpunchtiny
    "Oh. That's why I can't breathe."
    if fighter < -1:
        s "I never thought you'd try something like this."
        s "[player_name]..."
    elif fighter > 1:
        s "I thought you might try something like this..."
        s "But I never wanted it to end like this."
        "Neither did I."
    else:
        s "I didn't want it to end like this, [player_name]."
        "Neither did I."
    if lover > 0:
        "He held me tightly, and I was grateful for the warmth."
    else:
        "He held me tightly."
        "I couldn't do anything to shake him away now."
    camera:
        linear 3.0 blur 50
    "I could feel his heart beating faster and faster."
    "As mine slowed down."
    stop music fadeout 1.0
    stop ambient fadeout 1.0
    "And finally stopped."
    $ deathmessage = "You were stabbed in the back"
    $ persistent.endings.add("You were stabbed in the back")
    $ persistent.deathcounter += 1
    $ persistent.deathtokens += 1
    $ renpy.save_persistent()
    jump death

label night1_spiderscare:
    $ spiderscare = True
    hide renscare_idle onlayer farback
    hide spider_idle onlayer farback
    show spider_anim onlayer farback:
        xoffset 1000
        yoffset 1000
    pause 1.5
    hide spider_anim onlayer farback
    pause 0.2
    hide basement dark onlayer farback
    show basement dark:
        xoffset -500
        yoffset -400
        easeout 0.2 xoffset 0 yoffset 0
    hide pitchblack
    pause 0.2
    $ _skipping = True
    p "???"
    hide screen bar_HP
    hide screen bar_sanity
    $ renpy.choice_for_skipping()
    $ _skipping = False
    window hide
    show pitchblack
    show basement dark onlayer farback
    show renscare_idle onlayer farback:
        xoffset -703
        yoffset -254
    show screen renscare_button
    show screen basement_rest(night=1)
    show screen basement_struggle(struggleattempt=0, night=1)
    $ renpy.pause(hard=True)

label night1_renscare:
    hide renscare_idle onlayer farback
    hide spider_idle onlayer farback
    if meme:
        play sound ["<silence .2>","audio/sfx_meme_fox.ogg"]
    show renscare_anim onlayer farback:
        xoffset -703
        yoffset -254
    pause 0.8
    hide renscare_anim onlayer farback
    pause 0.2
    hide basement dark onlayer farback
    show basement dark:
        xoffset 500
        yoffset 400
        easeout 0.2 xoffset 0 yoffset 0
    hide pitchblack
    play sound "audio/sfx_door_close.ogg"
    pause 0.2
    $ _skipping = True
    "What... was that?"
    hide screen bar_HP
    hide screen bar_sanity
    menu:
        "\"Hey!\"":
            $ night1yelled = True
            p "{size=30}Come back!{/size}"
            p "Help me..."
            "Just as hopelessness closed in on me again, I heard thumping upstairs."
            show basement
            play sound "audio/sfx_door_open.ogg"
            "The door opened, and heavy footsteps descended."
            play music suspensenight fadeout 0.2 fadein 0.2
            show strade night at enterleft
            if player_name == "Buddy":
                s "Hey, Buddy."
            else:
                s "Hey, buddy."
            "I recoiled against the pole."
            if lover >= 2:
                "My heart was pounding."
                "I wasn't sure if it was fear or..."
                "I tried not to look at him."
            else:
                "Not him..."
            if meme:
                p "Wait..."
                p "You have that same symbol as a {i}tattoo{/i} even though you're always wearing it anyway?"
                s night smirk "Oh, yeah!"
                p "What even {i}is{/i} it?"
                s night smile "It's kind of a funny story!"
                s night "I saw this comic online and one of the guys in it looked just like me!"
                s night laugh "Well, maybe a little younger and skinnier, heh!"
                s night "He had a tattoo just like this, so I thought I'd get one too."
                p "Wow, you must have really liked that comic..."
                s night thinking "Ehh. It was okay. The pacing wasn't great."
                p "Then why would you get a tattoo and wear that patch all the time!?"
                s night smile "It's fun!"
                "I sighed loudly."
                s night question "Anyway, I heard you calling."
            else:
                s night knowing "I heard you calling."
            s night question "Was someone down here?"
            hide screen bar_HP
            hide screen bar_sanity
            menu:
                "Tell the truth":
                    $ rennoncon = True
                    show strade night
                    p "I... I don't know what I saw."
                    p "I think someone was looking at me."
                    p "But it's dark- and it was so fast, I-"
                    s night knowing "Oh."
                    "I waited for him to continue, to explain."
                    "But he just seemed to think for a moment."
                    if lie2:
                        s "That's the truth isn't it?"
                        s night smirk "I knew you'd find your honesty with me~"
                        s night knowing "You should try and get some sleep now, though."
                    else:
                        s "I think you should just try to get some sleep."
                    if talker > 1:
                        p "What?"
                    else:
                        "I furrowed my brows in confusion."
                        "What..?"
                    s "You'll need your rest."
                    s night smile "Big day tomorrow!"
                    if lover > 2:
                        "For some reason, my heart started racing at those words."
                    else:
                        "I shuddered at the thought."
                    s night smirk "Relax."
                    s night meansmirk "No one will bother you tonight."
                    show strade night meansmirk at leaveleft
                    hide strade
                    stop music fadeout 0.5
                    "Before I could reply, he turned and left."
                    show basement dark
                    play sound "audio/sfx_door_close.ogg"
                    play music basementmusic fadein 2.0
                    "He climbed the stairs and shut the door."
                    "I simply sat there, bewildered, for a moment."
                    "Did I even actually see anything..?"
                    "Something was bothering me about what he said, but I couldn't put my finger on it."
                    "I huffed out a sigh and slumped against my bonds."
                    hide screen bar_HP
                    hide screen bar_sanity
                    menu:
                        "Obey Strade and rest":
                            pass
                        "Stay awake":
                            "No! I have to do something!"
                            hide screen bar_HP
                            hide screen bar_sanity
                            $ renpy.choice_for_skipping()
                            $ _skipping = False
                            window hide
                            show pitchblack
                            show basement dark onlayer farback
                            show screen basement_rest(night=1)
                            show screen basement_struggle(struggleattempt=0, night=1)
                            $ renpy.pause(hard=True)
                    "I guess I might as well do what he says."
                    stop music fadeout 0.5
                    scene black with eyedissolve_close
                    "I'm so tired."
                    "I probably just imagined it."
                    "I chased the shadows from my mind and let myself relax."
                    "Eventually, I managed to fall asleep."
                    stop ambient fadeout 0.5
                    show pitchblack onlayer screens zorder 200 with quickdissolve
                    pause 2.0
                    hide pitchblack onlayer screens with quickdissolve
                    $ stat_health += 10
                    $ stat_sanity += 30
                    jump day2
                "Lie":

                    $ renreturn = True
                    $ lie3 = True
                    show strade night
                    p "I was... calling for you."
                    if lie2:
                        s night surprise "... Really?"
                        s night smirk "Is that the truth, [player_name]?"
                        "I backed into the pole behind me, feeling my cold sweat against the metal."
                        s night meansmirk "You wouldn't be lying to me {i}again{/i}, would you?"
                        "I tried to build a clumsy reply in my dry mouth."
                        s night laugh "BAHAHA!"
                        s night smirk "You look so worried!"
                        s night knowing "Why don't you tell me what you were calling me for, eh?"
                        "I swallowed a lump of terror back down."
                    else:
                        s "{nw}"
                        $ stat_love += 6
                        s night surprise "For me?"
                        s night question "Well, what do you need?"
                    hide screen bar_HP
                    hide screen bar_sanity
                    menu:
                        "\"I'm hungry.\"":
                            $ sandwich = False
                            p "Please... I'm starving."
                            "It wasn't even a lie."
                            s night surprise "Ahh. I forgot to come feed you!"
                            show strade night
                            "The relief at him believing me was giving way to annoyance at being starved by 'accident'."
                            show strade night at leaveright
                            hide strade
                            play sound "audio/sfx_fridge_open.ogg"
                            "He sauntered over to a small fridge and hummed."
                            s empty "Hmm. This is fresh!"
                            play sound "audio/sfx_fridge_close.ogg"
                            "He took something from the fridge and stopped in front of the sink."
                            play sound "audio/sfx_sink.ogg"
                            "He pulled out a cup from a cabinet and filled it with tap water."
                            show strade night food with quickdissolve
                            show bar_stomp_1 behind strade at bar_food_1_transform
                            show bar_stomp_2 behind strade at bar_food_2_transform
                            s "Here."
                            s "Water and roast beef sandwich."
                            if meme:
                                p "Um, do you have any bottled water?"
                                s "What?"
                                p "Tap water tastes weird..."
                                s "Tap water is better for you, don't be a baby."
                                p "I'm not! It's weird!"
                                s "It's not weird."
                                p "It tastes like pipes!"
                                s "It's tap water or nothing, [player_name]."
                                p "Fiiine..."
                                "He held the water up to my face."
                                p "Wait! One more thing?"
                                s "What."
                                p "Is the sandwich meat people?"
                                s "That's your {i}second{/i} concern?"
                                p "..."
                                p "Okay, fine. Just gimme."
                            else:
                                "I was embarassed at how quickly my mouth started watering."
                                "He held the water in front of my face and nodded."
                                "He's not going to untie me!?"
                                "I swallowed, hyper-aware of my dry throat."
                                "I can't worry about my pride now."
                            "I leaned forward and touched my lips to the rim of the cup."
                            if day1throat:
                                "He tilted it gently, and I gulped-"
                                "My injured tongue burned in response."
                                "I winced, but kept drinking."
                            else:
                                "He tilted it gently, and I gulped it greedily."
                            "About halfway through, I coughed and sputtered from trying to drink too quickly."
                            "He only laughed lightly and leaned in."
                            s night food teasing "Relax. I'm not going to take it away."
                            "My cheeks flushed."
                            if talker > 4:
                                p "I'm just really thirsty..."
                            else:
                                "I couldn't dwell on it."
                            "I leaned forward and let him offer me the rest."
                            s night food smile "Good!"
                            show strade night food
                            "He took the sandwich from its plastic bag and held it up for me in the same way."
                            "This time there was no hesitation."
                            "I immediately went in for a huge bite."
                            "It was probably an average sandwich, but right then, in that moment, it was divine."
                            if day1throat:
                                "I had to chew as little as possible and swallow carefully, but it was worth it."
                            else:
                                "I kept taking bites, trying to remind myself to chew properly."
                            "I was only semi-aware that he was watching me intently."
                            "I was too hungry to care."
                            "Eventually, he held the last bite-sized piece up to me, and I took it like the rest."
                            hide bar_stomp_1
                            hide bar_stomp_2
                            hide strade with dissolve
                            show strade night with quickdissolve
                            "As I chewed and finally finished eating, he dusted his hands off."
                            $ stat_health += 10
                            $ stat_sanity += 20
                            $ night1fed = True
                            "A wave of intense relief washed over me."
                            "I hadn't realized how bad it was."
                            if talker > 4:
                                if lover > 0:
                                    p "Thank you... it was really good."
                                else:
                                    p "That was good..."
                            s night smile "You look so much happier!"
                            "I was snapped back to my reality with him in front of me."
                            s night knowing "I'm glad you called me."
                            s night laugh "Now you'll have more energy tomorrow!"
                            show strade night
                            "The word 'tomorrow' seemed to echo in my head."
                            s night question "But you still need your rest, eh?"
                            s night smirk "So get some sleep."
                            if meme:
                                s "Oh,"
                                s "The sandwich was always just beef, by the way."
                            show strade night smirk at leaveleft
                            hide strade
                            stop music fadeout 0.5
                            "He made his way over to the staircase, then climbed the stairs, humming again."
                            show basement dark
                            play sound "audio/sfx_door_close.ogg"
                            "And once again, I was left alone in the dark."
                            "I finally let go of the tension I was holding."
                            "That went... a lot better than I expected."
                            "The terror of the situation was ebbing away and there was a meal in my stomach."
                            scene black with eyedissolve_close
                            "My heavy eyelids slid closed."
                            "I fell asleep soon after."
                            stop ambient fadeout 0.5
                            show pitchblack onlayer screens zorder 200 with quickdissolve
                            pause 2.0
                            hide pitchblack onlayer screens with quickdissolve
                            $ stat_health += 10
                            $ stat_sanity += 30
                            jump day2
                        "\"I'm cold.\"":
                            show strade night laugh
                            "He stared at me incredulously for a moment before cracking into a sharp laugh."
                            s night question "You're {i}cold?{/i}"
                            s "You called me for this?"
                            if talker > 4:
                                if joker >= 2:
                                    p "It's freezing!"
                                    p "I don't think torturing me will be as much fun if I can't feel my limbs."
                                    s night laugh "BAHAHA!"
                                    s night smile "You're a very funny one!"
                                    s night knowing "And so delicate, too."
                                else:
                                    p "Hey, you're the one who said you wanted me to 'rest'."
                                    "I tried to sound confident, but I could feel it slipping from me."
                                    p "So I need to be able to sleep... right?"
                                    s night laugh "Haha! I didn't know you were so delicate!"
                            else:
                                p "I... uh... can't sleep."
                                s night knowing "I didn't know you were so... delicate."
                            "I could feel my cheeks flushing."
                            s night "That's all right, though."
                            s night smile "Actually, it's more than all right!"
                            s "I'm glad for this."
                            s night knowing "We'll have lots of fun tomorrow."
                            "I couldn't help but gulp."
                            s night laugh "Haha!"
                            s night smile "Well."
                            s night knowing "Don't worry. I'll turn the heat up."
                            s night "I want you to get lots of rest."
                            if talker > 1 and fighter < 3:
                                p "... Thank you."
                                "He only grinned in reply."
                            show strade night at leaveleft
                            hide strade
                            stop music fadeout 1.0
                            "He gave me a little nod before he left."
                            show basement dark
                            play sound "audio/sfx_door_close.ogg"
                            "As he thumped back up the stairs and closed the door, I heaved a sigh of relief."
                            "That could have been a lot worse."
                            scene black with eyedissolve_close
                            "I leaned against the pole and started to relax."
                            "I really should try to sleep, if I want any chance of getting out of here."
                            "I started to drift off."
                            "And to my surprise... it got warmer."
                            stop ambient fadeout 0.5
                            show pitchblack onlayer screens zorder 200 with quickdissolve
                            pause 2.0
                            hide pitchblack onlayer screens with quickdissolve
                            $ stat_health += 10
                            $ stat_sanity += 30
                            jump day2
                        "\"I saw a spider.\"":
                            if spiderscare:
                                show strade night
                                "He stopped and stared at me for a second."
                                s night stare "What kind of spider."
                                p "Huh?"
                                p "I don't know... like a black one I guess."
                                p "It was kind of cute?"
                                s "..."
                                s "Where is it?"
                                p "I don't know. It just kind of disappeared..."
                                s night worry "Shit."
                                s "Shit shit shit..."
                                s "I have to tell Ren."
                                s "This can't be happening again."
                                p "What!?"
                                s night stare "Just stay here."
                                show strade night stare at leaveleft
                                hide strade
                                stop music fadeout 1.0
                                p "I'M TIED TO THE POLE, STRADE."
                                scene basement dark
                                play sound "audio/sfx_door_close.ogg"
                                p "Come back!!!" with vpunchtiny
                                p "What's up with the spider!?"
                                p "Man... what the fuck..."
                            else:
                                show strade night laugh
                                "He immediately burst out laughing."
                                s night smile "You saw a spider?"
                                s night "Yes, spiders do sometimes live in basements!"
                                "I shifted nervously, hoping he would take my fear as embarassment."
                                p "I just... ah... It scared me."
                                s night question "It did, eh?"
                                "He scanned the room briefly."
                                s night knowing "Well, no sign of a scary spider now."
                                "I tried my best to look relieved, offering a shaky smile."
                                s night "You're very easy to scare..."
                                $ stat_love += 3
                                s night smirk "That's no problem."
                                s night "But you should try to forget about spiders for now."
                                s "You need to rest."
                                s night smile "Big day tomorrow!"
                                "I pressed myself against the pole."
                                show strade night smile at leaveleft
                                hide strade
                                stop music fadeout 1.0
                                "He flashed me a grin before he left."
                                scene basement dark
                                play sound "audio/sfx_door_close.ogg"
                                "He climbed back up the stairs as I weathered a new wave of fear."
                                "I suppose it could have been worse."
                            scene black with eyedissolve_close
                            "I closed my eyes and tried to will myself to calm down."
                            "Eventually, my body let go of its tension."
                            "But as I fell asleep, an echo of shining eyes played in my mind."
                            stop ambient fadeout 0.5
                            show pitchblack onlayer screens zorder 200 with quickdissolve
                            pause 2.0
                            hide pitchblack onlayer screens with quickdissolve
                            $ stat_health += 10
                            $ stat_sanity += 30
                            jump day2
                        "\"Please just tell me what you want from me...\"" if crier > 3:
                            p "I can't sleep, I can't stop trying to figure it out-"
                            s night warm "Ah."
                            s night "You must be a very curious type."
                            "I bit my lip and stared at him, willing him to answer my question."
                            s night warm "I want to see you cry and beg."
                            s "I want to see you filled with pain and terror, and the fear of death."
                            s "I want to feel it with you..."
                            s night question "Do you understand yet?"
                            p "I-"
                            s night warm "We're going to share a very special experience."
                            s night smirk "Now rest."
                            show strade night smirk at leaveleft
                            hide strade
                            stop music fadeout 1.0
                            "He left me alone and bewildered."
                            scene black with eyedissolve_close
                            play sound "audio/sfx_door_close.ogg"
                            "I leaned against the pole and tried to relax."
                            "I pushed the words 'special experience' from my mind."
                            "And eventually sunk into the void of sleep."
                            stop ambient fadeout 0.5
                            show pitchblack onlayer screens zorder 200 with quickdissolve
                            pause 2.0
                            hide pitchblack onlayer screens with quickdissolve
                            $ stat_health += 10
                            $ stat_sanity += 30
                            jump day2
                        "???" if crier <= 3:
                            pass
        "Stay quiet":
            $ renreturn = True
            "I clamped my stunned mouth shut."
            "Whatever that was... it can't be good."
            "I shook my head, trying to remember what I saw."
            "It couldn't have been him."
            "Was it a person..? Or..."
            "I let out an exasperated breath."
            "I should just forget about it."
            "I have enough to worry about."
            $ renpy.choice_for_skipping()
            $ _skipping = False
            hide screen bar_HP
            hide screen bar_sanity
            window hide
            show pitchblack
            show basement dark onlayer farback
            show screen basement_rest(night=1)
            show screen basement_struggle(struggleattempt=0, night=1)
            $ renpy.pause(hard=True)
label day2:
    $ _skipping = True
    hide screen bar_HP
    hide screen bar_sanity
    $ _history = False
    jump dream_label
    label dream_wake:
    $ _history = True
    $ save_name = "Day Two - " + player_name
    show screen bar_HP
    show screen bar_sanity
    "..." with hpunchhard
    p "Ugh..?"
    "Something was shaking me."
    play ambient basement fadein 0.5
    play music suspensestrade fadein 0.5
    scene basement
    show strade close
    camera:
        blur 50
        linear 1.5 blur 0.0
    with eyedissolve_open

    if liebchen:
        s "Good morning, mein liebchen!"
    else:
        s "Good morning, mei- ah, [player_name]!"
    s close slutty "Or maybe I should say 'good noon'?"
    s close "You were sleeping very deeply!"
    "My nervous system was awake but my brain was still catching up."
    "The dull throb in my legs made itself known against my will."
    s close thinking "I wanted to let you rest... but I can't wait any longer!"
    s close "We have so much to do!"
    if lover < 2:
        "I pulled my knees in closer to my body."
        "I really didn't want to find out what his plans were."
    else:
        "I knew I wasn't going to like where this was going."
        "But somehow... I was surprisingly glad for the company."
    s "Ah, but first, a couple things."
    $ cameratime = True
    s close slutty "You don't mind if I film, do you?"
    $ cameratime = False
    hide screen bar_HP
    hide screen bar_sanity
    menu:
        "\"What do you mean 'film'?\"":
            $ crier += 1
            s close manic "It's a hobby!"
            s close thinking "Maybe it's a little... perverted."
            s close blush "But I want to remember our time together~"
        "\"No, you can't film me!\"":
            s close "\"No\"?"
            show strade close laugh
            "He laughed, as if I was joking with him."
            $ stat_sanity -= 10
            s close slutty "I'm already filming."
            s "I just wanted to see if it bothered you~"
            "I clenched my jaw in frustration."
            $ fighter += 1
        "\"Uh... Sure...\"":
            $ fighter -=  1
            $ crier -= 1
            s close surprised "It's okay?"
            $ stat_love += 6
            s close blush "Ah... you're so sweet~"
            if strade_love >= 100:
                jump lovedeath
        "\"Why even ask me? You're just going to do whatever you want anyway.\"":
            $ talker += 1
            show strade close laugh
            "He laughed in response."
            s close slutty "I am."
            s close "I just wanted to know what you think!"
            $ stat_love += 3
            s close cut "But it seems like you're ready to... let me do what I want."
            if strade_love >= 100:
                jump lovedeath
            s close manic "That's good."
        "Refuse to answer":
            $ talker -= 1
            if talker < -5:
                jump quietdeath
            if talker > 3:
                s close manic "Really? Nothing?"
                s close thinking "You usually have more to say..."
                $ stat_love -= 3
                s close bored "I hope you don't plan to become boring."
                s close thinking "Or else this tape won't be very good at all!"
            else:
                s close manic "No? Yes?"
                s close bored "Hm."
                s "I hope you have more to say later."
                s close thinking "Or else this will be a boring tape!"
            show strade close slutty
            "He chuckled to himself, but I didn't really see what was so funny."
    show strade close2 with quickdissolve:
        yalign 0.0
    s "Don't worry, you won't even notice it."
    show basement:
        easein 0.25 xalign 0.0
        pause 0.5
        easeout 0.25 xalign 0.5
        easein 0.25 xalign 1.0
        pause 0.5
        easeout 1.0 xalign 0.5
    show strade close2:
        easein 0.25 xcenter 1.0
        pause 0.5
        easeout 0.25 xcenter 0.5
        easein 0.25 xcenter 0.0
        pause 0.5
        easeout 1.0 xcenter 0.5
    if meme:
        show meme_camera:
            easein 0.25 xcenter 1.5
            pause 0.5
            easeout 0.25 xcenter 1.5
            easein 0.25 xcenter 0.8
            pause 0.5
            easeout 1.0 xcenter 1.5
    "I looked around, trying to find a camera."
    show basement:
        xalign 0.5
    show strade close2:
        xcenter 0.5
    s close2 knowing "See?"
    "I couldn't find it."
    "I sighed and let it go."
    "I'm sure the camera is the least of my problems."
    show strade close2 lookdown
    "He suddenly pulled something from his pocket, causing me to flinch slightly."
    s "I also have something for you."
    show strade close2 granola
    "A... granola bar?"
    if night1fed:
        s close2 granola smirk "You seemed pretty hungry last night."
        s close2 granola "So let's start off with a bit of breakfast, eh?"
    else:
        s close2 granola sheepish "I realized I've been forgetting to feed you!"
        s "I can't have you passing out from hunger, of all reasons!"
    s close2 granola "You need your energy!"
    show strade close2 granola give
    "He unwrapped the bar and held it up to my face."
    hide screen bar_HP
    hide screen bar_sanity
    if knife:
        show screen knifeattack("failure",placement="side")
    menu:
        "Eat the bar carefully":
            $ fighter -= 1
            show strade close2 granola give:
                easein 0.2 zoom 1.05
            "I leaned forward and took a tiny bite of the bar."
            "I watched him carefully for a reaction."
            "For some kind of trick."
            "But he simply held the bar patiently."
            "Hunger began to overtake my caution."
            if day1throat:
                "Swallowing brought a wave of pain."
                "My throat... it hadn't healed."
                "I steeled myself against the pain."
                "I'm too hungry."
            show strade close2 granola give2
            "I started eating the bar in earnest."
            "I ignored his attentive stare."
            "The bar was less sweet than I expected."
            "It tasted more like some kind of healthy meal replacement thing."
        "Eat the bar quickly":

            show strade close2 granola give3:
                easein 0.2 zoom 1.05
            "I immediately went for the bar and took a huge bite."
            "I didn't care how I looked anymore. I was hungry."
            if day1throat:
                "Swallowing brought a wave of pain."
                "My throat... it hadn't healed."
                "I steeled myself against the pain."
                "I'm too hungry."
            show strade close2 granola give
            "I barely chewed the first bite before going in for another."
            "I half expected him to tear the bar away, to trick me somehow."
            "But he held it steady as I ravenously wolfed it down."
            s close2 granola give3 "Hungry, eh?"
            "I answered his question by yanking a chunk of bar from his hand with my teeth."
            s close2 granola laugh "Haha!"
            $ stat_love += 5
            s close2 granola give2 "You can chew! I won't take it away."
            "I huffed out a breath and slowed down a little."
        "\"I don't want it.\"":
            $ day2bar = True
            $ fighter += 1
            $ crier -= 1
            show strade close2 granola
            "He flicked the bar in front of me."
            s close2 granola question "Really?"
            s "You sure?"
            "I {i}was{/i} hungry... But I wasn't about to let him know that."
            p "I don't want it."
        "Say nothing and refuse to eat":

            $ day2bar = True
            $ fighter += 1
            $ talker -= 1
            $ crier -= 1
            show strade close2 granola
            "He wiggled the bar for a moment, waiting for a response."
            s close2 granola question "... Not hungry?"
            "I turned my face away from the bar."
            if talker < -5:
                hide screen knifeattack
                jump quietdeath
    hide screen knifeattack
    if day2bar:
        s close2 knowing "Well! I won't make you, then."
        hide strade with quickdissolve
        show strade granola lookdown with quickdissolve
        "He stood up and took a bite of the bar himself."
    else:
        "Before I knew it, he was holding a piece too small for me to bite away."
        "He took my momentary hesitation as an invitation."
        show strade close2 granola give3
        "He pushed the last bit between my lips, brushing his fingers over my skin just a little too long."
        if strade_love >= 100:
            jump lovedeath
        hide strade with quickdissolve
        show strade smile with quickdissolve
        "He stood up and dusted his hands off on his shirt."
        $ stat_sanity += 10
        $ stat_health += 10
        "The tiny meal did make me feel a little better."
        hide screen bar_HP
        hide screen bar_sanity
        menu:
            "\"Um... Thank you.\"":
                $ lover += 1
                $ fighter -= 1
                "I leaned forward slightly as I spoke."
                "After all the pain yesterday... it just felt nice."
                if lover < -2 and not lover_surprise:
                    $ lover = 0
                    $ lover_surprise = True
                    call mercurial_checker from _call_mercurial_checker_10
                    s surprised "You're so sweet suddenly!"
                    s "Is the way to your heart through your stomach?"
                    $ stat_love += 5
                    s laughing "What a fun surprise!"
                    if strade_love >= 100:
                        jump lovedeath
                else:
                    s surprised "You're so sweet!"
                    $ stat_love += 5
                    s smile "-And you're very welcome, of course."
                    if strade_love >= 100:
                        jump lovedeath
            "\"... Thanks.\"":
                $ lover -= 1
                $ fighter -= 1
                "The phrase came out reluctantly."
                s laughing "Haha! Still polite, eh?"
                s smirk "I can tell that was difficult for you~"
            "Don't thank him":
                pass
        show strade knowing
        s "Ahhh."
        "My relief was short lived."
        "He was staring at me."
    "I shifted nervously as he studied my body."
    if day2bar:
        s granola knowing "Your stitches look pretty good!"
    else:
        s smirk "Your stitches look pretty good!"
    if brokenleg:
        if day2bar:
            s granola thinking "And your leg... well, that's not looking so good."
            s granola knowing "But we can't expect much for that."
        else:
            s thinking "And your leg... well, that's not looking so good."
            s smirk "But we can't expect much for that."
    "I looked down at my mangled body."
    "My throat tightened."
    $ stat_sanity -= 2
    "He's going to do more."
    if day2bar:
        s granola knowing "You look scared."
    else:
        s knowing "You look scared."
    "He shifted his weight just a bit closer."
    s "Two nights alone, tied to a pole in a strange man's basement..."
    $ stat_sanity -= 2
    s "I'm sure you know that no one will find you here."
    if day2bar:
        s granola interested "So... it's just you. And me."
        if meme:
            s "I'm excited... you're excited."
            p "I'm not excited."
            s granola thinking "..."
            s bored "Not even a little?"
            p "Uhhh."
            p "I guess a bit."
            s granola laughing "Yay!"
            show strade granola interested
            s "I'm gonna kill you!"
        "He took another bite of the bar, and spoke again while chewing."
    else:
        s interested "So... it's just you. And me."
    if not (meme and day2bar):
        s "And you know I'm going to kill you."
    s "Do you think it'll be today?"
    if day2bar:
        s granola knowing "Or... will I just play with you again?"
    else:
        s knowing "Or... will I just play with you again?"
    "I squeezed my legs together."
    $ stat_sanity -= 3
    "What is he going on about!?"
    if day2bar:
        s granola manic "Maybe I'll... cut all your new stitches open!"
    else:
        s manic "Maybe I'll... cut all your new stitches open!"
    s "Or maybe I'll cut out one of your organs and make you eat it~"
    $ stat_sanity -= 7
    s "I bet you'd look so cute with your liver in your mouth..."
    if day2bar:
        s granola laughing "Haha! You're going a bit pale!"
        show strade lookdown
        "He finished the bar, crumpled the wrapper, and stuffed it in his pocket."
        $ stat_sanity -= 5
        "My stomach gnawed visciously at me for my decision to refuse the food."
    else:
        s laughing "Haha! You're going a bit pale!"
    s relaxed "Okay. Okay."
    s knowing "I have a better idea."
    "I really didn't want to hear any more of his 'ideas'."
    "I almost wished he'd just stop talking and get it over with..."
    s question "Why don't I let you have some control, eh?"
    s interested "You get to choose what we do next."
    hide screen bar_HP
    hide screen bar_sanity
    menu:
        "\"I choose you letting me go!\"":
            $ joker += 1
            if joker > 4:
                s bigsmile "Bahahaha!"
                $ strade_love += 5
                s smirk "You always make me laugh~"
            else:
                s bigsmile "Ahhhh. Ha."
                s knowing "... No."
        "\"Please... no more!\"":
            $ crier += 1
            $ talker += 1
            s surprised "What, you're scared of decisions?"
            p "I-"
            s knowing "Ahh. Because once you decide, the result is your fault. Right?"
            p "That's not what I meant..."
            s question "No?"
            s bigsmile "Well, let's get to your decision then!"
        "\"You can do whatever you want to me...\"" if lover > 4:
            $ lover += 1
            show strade surprised
            "The words were out of my mouth before I could think about them."
            "My cheeks were suddenly on fire."
            s interested "What was that?"
            $ stat_love += 5
            if strade_love >= 100:
                jump lovedeath
            s smirk "Have you already gone a bit crazy? It's too early for that!"
            s "Besides... it won't get you out of making a decision."
            s bigsmile "I really want to know what you pick!"
        "???" if lover <= 4:
            pass
        "Wait quietly":
            pass
    "I swallowed nervously."
    hide strade with quickdissolve
    pause 0.2
    if meme:
        show strade turnedaround meme with quickdissolve
    else:
        show strade turnedaround with quickdissolve
    "He turned to the cabinets and took his time looking at different tools."
    "I couldn't quite see what he was doing, but I heard a click."
    s "Yes... this is good."
    s "Manual versus automatic!"
    play sound "audio/sfx_drill_short.ogg" volume 0.2
    "I heard the unmistakable whirr of a drill."
    if meme:
        s rumble "RAAH!" with vpunch
        p "FUCK!"
        show strade laughing
        p "GOD DAMN IT!"
        p "Come on, man..."
        show strade hiddenhands
        s "Okay, okay. [player_name], here's your choice."
    else:
        hide strade with quickdissolve
        pause 0.2
        show strade hiddenhands with quickdissolve
        s "Okay [player_name], here's your choice."
    play music submenu fadeout 0.2 fadein 0.2
    show black onlayer overlay:
        alpha 0
        linear 0.2 alpha 1.0
    pause 0.2
    hide strade
    hide screen bar_HP
    hide screen bar_sanity
    window hide
    $ renpy.choice_for_skipping()
    $ _skipping = False
    show basement onlayer back:
        ycenter 0.5
        xcenter 0.5
        zoom 1.0
        easeout 0.25 ycenter 0.75
        easeout 18.0 zoom 0.8
    show strade hammerdrill onlayer inyourface:
        ycenter 0.5
        xcenter 0.5
        zoom 0.7
        easeout 0.25 ycenter 0.75
        easeout 18.0 zoom 0.9 ycenter 0.8
    show screen hammerdrill
    show black onlayer overlay:
        linear 0.5 alpha 0.0
    pause 0.5
    hide black onlayer overlay
    s empty "Drill... or hammer?{w=3}{nw}"
    $ renpy.pause(hard=True)
label day2_drill:
    $ _skipping = True
    $ day2choice = "drill"
    p "The drill!{w=1}{nw}"
    p "I choose the drill...{w=2}{nw}"
    show black onlayer overlay:
        alpha 0
        linear 0.2 alpha 1.0
    pause 0.2
    hide strade hammerdrill onlayer inyourface
    hide basement onlayer back
    show basement
    show strade drillchoice
    show black onlayer overlay:
        linear 0.5 alpha 0.0
    play music torture1 fadeout 0.5 fadein 0.5
    pause 0.5
    hide black onlayer overlay
    s "The drill?"
    s bothsmile "Good choice!"
    s bothknowing "I was secretly hoping you would choose it..."
    "{nw}"
    if knife:
        show screen knifeattack("failure",placement="side")
    hide strade with quickdissolve
    show basement:
        easein 0.2 yalign 0.4
    pause 0.2
    show strade close drill with quickdissolve
    "He put the hammer down and kneeled next to me."
    play sound "audio/sfx_drill.ogg" volume 0.2
    "I flinched as he pulled the trigger and waved the spinning drill bit in my face."
    s close drill manic "This can do a lot of damage, you know?"
    s close drill sadistic "You're pretty brave to be picking it!"
    "I felt like I was being pushed through a corridor."
    "Sweat and heat... walls closing and pushing me closer to a killing machine."
    show strade close lookdown with quickdissolve
    "I smelled blood and envisioned a slaughterhouse."
    "His free hand running over my thigh shocked me out of the vivid scene in my head."
    s close cut "Your legs are ahh... a bit chewed up still."
    s close surprised "Maybe we should give your arms some attention?"
    hide screen knifeattack
    show strade close slutty
    play sound "audio/sfx_shuffle.ogg"
    "I tried to shift my position defensively, but as usual, it was no use." with hpunchtiny
    "Trying to turn away only exposed my shoulder to him more."
    show strade close drill with quickdissolve
    s "Which hand do you mostly use?"
    hide screen bar_HP
    hide screen bar_sanity
    menu:
        "\"I'm left-handed...\"":
            show strade close surprised with quickdissolve
            s "Really?"
            s close laugh "Just like me!"
            "He chuckled warmly."
            show strade close
            p "Uh... yeah."
            if lover > 1:
                "Even with the looming dread of the drill, some part of me was comforted by the conversation."
            s close slutty "I'll do your other arm then."
            s close "Who knows if you might need to use it again?"
        "\"I'm right-handed...\"":
            show strade close laugh with quickdissolve
            s "Of course!"
            s close slutty "Don't worry, I'll do your other arm."
            s close "Who knows if you might need to use it again?"
        "\"I'm not telling you anything!\"":
            $ fighter += 1
            $ talker -= 1
            if talker > 3:
                show strade close bored with quickdissolve
                s "Tsk."
                s close serious "You usually tell me {i}everything{/i}."
                $ stat_love -= 5
                s close annoyed "I thought we were closer than that."
                show strade close lookdown
                "He shrugged passively."
                s close slutty "I'll just do your left then."
            else:
                show strade close lookdown with quickdissolve
                "He shrugged passively."
                s close slutty "I'll just do your left then."
        "\"I don't know!\"":
            $ fighter -= 1
            $ crier += 1
            if crier > 3:
                "I couldn't think properly; tears pricked the corners of my eyes."
            show strade close laugh with quickdissolve
            "He laughed wholeheartedly."
            s "{nw}"
            $ stat_love += 5
            s close question "You forgot which hand you use?"
            if strade_love >= 100:
                s close blush "Ah... that's so cute..."
                jump lovedeath
            s close laugh "You're so funny!"
            show strade close lookdown
            "He took a moment to settle himself."
            s "Okay."
            s close sadistic "I'll just pick for you, don't worry."
    "{nw}"
    show strade grabbing sadistic with quickdissolve
    "He grabbed my arm."
    play music torture2 fadeout 0.2 fadein 0.2
    "He wasn't waiting anymore. Panic exploded to the front of my mind."
    "Then he pushed the cold, blunt tip into my skin with bruising force."
    s grabbing "Get ready."
    $ stat_health -= 5
    $ stat_sanity -= 10
    show strade grabbing manic
    show effect_bloodsplatter_thick onlayer transient
    show red behind strade:
        alpha 0
        linear 0.2 alpha 0.5
    play sound "audio/sfx_drill_wet.ogg"
    "The next moment was an explosion of sound and pain." with vpunchtiny
    "The spinning metal tore through my flesh with vicious force."
    show effect_bloodsplatter onlayer transient
    "My blood splattered my own face." with vpunchtiny
    "I hardly even realized I had been screaming."
    if sanity <= 0 or health <= 0:
        jump healthsanitydeath
    "He wasn't letting go. He wasn't stopping." with vpunchtiny
    "So much noise... the drill, my screaming... and..."
    "He was screaming too."
    show red:
        linear 1.0 alpha 0.0
    show strade grabbing panting
    "Suddenly the drill stopped."
    "He was panting and shaking."
    "The bit was still lodged deep in my arm."
    "My scream had devolved into a trembling moan of pain that sounded so alien to me."
    s grabbing question "Think it'll go through the bone?"
    "His voice was so slow and heavy that I didn't register what he said at first."
    "I tried to ready myself this time."
    hide screen bar_HP
    hide screen bar_sanity
    menu:
        "Tense up":
            "I tensed my body and clenched my teeth."
            $ stat_health -= 20
            $ stat_sanity -= 5
        "Relax":
            "I relaxed my muscles and accepted my fate."
            $ stat_health -= 5
            $ stat_sanity -= 20
    show effect_bloodsplatter_thick onlayer transient
    show strade grabbing manic
    show black behind strade
    play sound "audio/sfx_drill_bone1.ogg"
    "He pulled the trigger and an agony like I've never felt shot through my arm to the rest of my body." with vpunchtiny
    show black zorder 2 with eyedissolve_close
    pause 2.0
    s grabbing "Hey! Hey!" with hpunchtiny
    hide black with eyedissolve_open
    if sanity <= 0 or health <= 0:
        jump healthsanitydeath
    s "Don't pass out!"
    "My whole arm hurt so much that even my fingertips felt like they were bruised and broken."
    hide strade with quickdissolve
    show strade close2:
        yalign 0.0
    with quickdissolve
    "I could barely tell when he pulled the bit out from my arm."
    s close2 chillsmirk "That's good..."
    if knife:
        show screen knifeattack("failure",placement="side")
    show strade close2 granola give2
    "He briefly cupped my chin and looked at my face."
    s close2 granola give "Yeah... you can handle a little more."
    show strade close2 chillsmirk
    "I tried to say no, to scream, but it felt like I couldn't control my tongue."
    "I only managed a garbled mess of panic and distress."
    hide screen knifeattack
    show strade close2 lookdown
    "He moved the drill bit over my knee."
    if brokenleg:
        s "I'll be nice..."
        s "And put it in the leg you already ruined last night."
    else:
        s "Can't really have you {i}running around{/i} anyway."
    p "NO-"
    $ stat_health -= 5
    $ stat_sanity -= 20
    show strade close2 sadistic2
    show effect_bloodsplatter_thick onlayer transient with vpunchtiny
    play sound "audio/sfx_drill_bone2.ogg"
    pause 0.2
    show black with eyedissolve_close
    "For a fleeting moment, I experienced true Hell."
    if sanity <= 0 or health <= 0:
        jump healthsanitydeath
    "In that split second, I felt the drill spin back to life, tearing through my skin."
    "Then crunching, grinding through the bone just beneath."
    "My head was pounding."
    "No, my whole body was throbbing."
    "My throat was so sore, I tasted blood."
    "Was I screaming..?"
    play music suspensestrade fadeout 1.0 fadein 1.0
    camera:
        blur 50
    show strade grabbing question
    hide black with eyedissolve_open
    camera:
        linear 1.0 blur 0
    s "... -ome on. Come on!"
    s grabbing "There you go!"
    "My arm.... My knee..."
    "The pain was so overwhelming I was feeling nauseous."
    hide strade with quickdissolve
    show strade close with quickdissolve
    s "Stay with me..."
    s close nervous "I know... I know."
    s close thinking "It was too much."
    if knife:
        if sanity < 20 and fighter > 3:
            "I couldn't think straight."
            "The knife burned beneath me."
            "I won't let him hurt me anymore!"
            "I gripped it and lunged."
            jump knifeattackfailure2
        show screen knifeattack("failure",placement="side")
    show strade close slutty
    "He was petting my head."
    if lover > 0:
        "Somehow, it made the pain feel slightly better."
        "I ground my teeth."
        "Part of me felt stupid for enjoying it."
        "But the rest of me was just willing to accept any tiny relief."
        "No matter where it came from."
    else:
        "I jerked my head to shake off his hand."
        "He huffed in an amused way and withdrew his hand."
    s close blush "I know it hurts~"
    hide screen knifeattack
    s close slutty "There's a bright side to the drill though!"
    s close "Small holes! You won't need any stitches."
    hide screen bar_HP
    hide screen bar_sanity
    menu:
        "Cry":
            $ crier += 2
            "I had no walls or reservations left."
            $ stat_sanity += 10
            "I broke down and started sobbing."
            if crier <= 1 and not crier_surprise:
                $ crier_surprise = True
                call mercurial_checker from _call_mercurial_checker_11
                $ crier = 1
                s close surprised "Oh?"
                s "Did you finally crack?"
                show strade close blush
                "His rough thumb smeared the mix of blood and tears over my cheek."
                s close cry "I was wondering if you could cry at all!"
                s "It's a good surprise though."
            else:
                show strade close cry
                "His rough thumb smeared the mix of blood and tears over my cheek."
                s "That's good..."
            $ stat_love += 5
            s close blush "Let it out."
        "Groan in pain":
            show strade close slutty
            "I didn't have the energy to acknowledge his banter."
            "I just wanted him to stop already."
        "\"Fuck off.\"":
            $ lover -= 1
            if lover > 2 and not lover_surprise:
                $ lover_surprise = True
                call mercurial_checker from _call_mercurial_checker_12
                $ lover_surprise_positive = False
                $ lover = 1
                s close surprised "\"Fuck off\"?"
                s "I'm surprised; You were so friendly before! Haha!"
                s close slutty "But I guess everyone has their limits, eh?"
            else:
                s close laugh "Ha ha!"
                s close slutty "Fair enough."
        "\"Oh, well, {i}yippee{/i} for small holes then!\"":
            $ joker += 1
            $ crier -= 1
            if joker <= 1 and not joker_surprise:
                $ joker_surprise = True
                call mercurial_checker from _call_mercurial_checker_13
                $ joker = 1
                show strade close surprised
                "For a moment he seemed stunned,{w=1.0}{nw}"
                show strade close laugh
                "For a moment he seemed stunned, then he burst into a fit of laughter."
                s "I didn't know you could be so funny!"
                $ stat_love += 5
                s close blush "Oh, you {i}are{/i} full of surprises, aren't you?"
            else:
                show strade close laugh
                "He let out a strangely gentle laugh."
                s "{nw}"
                $ stat_love += 5
                s close blush "I love your sense of humour~"
    show strade close lookdown
    "He seemed to be examining my leg, though pain seized most of my attention."
    if strade_love >= 100:
        jump lovedeath
    s "Mmm. Just a bandage, I think."
    "{nw}"
    hide strade with quickdissolve
    show basement:
        easein 0.2 yalign 0.5
    pause 0.2
    if meme:
        show strade turnedaround meme with quickdissolve
    else:
        show strade turnedaround with quickdissolve
    play sound "audio/sfx_rummage.ogg"
    "He got up and rummaged through his cabinets again."
    show basement:
        easein_bounce 0.5 yoffset 200
    if meme:
        show strade turnedaround meme:
            easein_bounce 0.5 yoffset 200
    else:
        show strade turnedaround:
            easein_bounce 0.5 yoffset 200
    show black:
        alpha 0.0
        linear 5.0 alpha 0.5
    "I slumped against the pole."
    "I breathed a shaky sigh of relief."
    "My whole body hurt like hell, but at least he seemed to be winding down."
    "And... I survived."
    play sound "audio/sfx_sink.ogg"
    "I heard him washing his hands in the sink."
    hide strade
    hide black
    with quickdissolve
    show basement:
        easein 0.2 yoffset 0 yalign 0.4
    pause 0.2
    show strade close2:
        yalign 0.0
    with quickdissolve
    "Then he came back."

    if liebchen:
        s close2 warm "Okay, mein liebchen~"
    else:
        s close2 warm "Okay, [player_name]."
    "He revealed a wad of wet paper towel."
    show strade close2 chill
    "He raised it to my arm, and I winced, remembering the alcohol."
    "But it was just water."
    show strade close2 lookdown
    "The pressure still hurt my damaged muscle, but the water was warm."
    if lover >= 5:
        "My cheeks flushed as he touched me."
        "He wasn't even gentle, but..."
        "I wanted more."
    else:
        "On the grand scale of things he'd done to me, this wasn't so bad."
        "I found myself relaxing slightly, in spite of it all."
    s close2 interested "You've got blood on your face too!"
    show strade close2 granola give
    "Before I could answer, he raised the wet towel- now pink with my blood- to my face."
    if knife:
        if sanity < 20 and fighter > 3:
            "I couldn't think straight."
            "The knife burned beneath me."
            "I won't let him hurt me anymore!"
            "I gripped it and lunged"
            jump knifeattackfailure2
        show screen knifeattack("failure",placement="side")
    hide screen bar_HP
    hide screen bar_sanity
    menu:
        "Squirm away from it":
            $ lover -= 1
            "I couldn't stand him touching me anymore."
            show strade close2 interested:
                easein 0.1 xcenter 0.7
            show basement:
                easein 0.1 xcenter 0.7
            "I jerked my face away."
            show strade close2 touch smirk:
                easein_bounce 0.2 xcenter 0.5
            show basement:
                easein_bounce 0.2 xcenter 0.5
            "Then I gasped as he gripped my chin roughly."
            s close2 granola give2 "It's better if you're clean!"
            show strade close2 granola give
            "He rubbed my face harder with the paper towel as I tried and failed to escape his grip." with hpunchtiny
            "There was something humiliating about it."
            s close2 granola give2 "Don't be so fussy."
            s close2 touch knowing "You don't want infection, do you?"
            "I just clenched my jaw."
        "Let him work":
            "I didn't see the need to fight him on this."
            "He was working fairly gently and..."
            show strade close2 granola give2
            "Honestly, it felt nice."
        "???" if lover <= 2 or sanity >= 60:
            pass
        "Moan softly" if lover > 2 and sanity < 60:
            $ lover += 1
            show strade close2 warm
            "As soon as he ran the warm towel over my skin, I melted."
            show strade close2 interested
            "His hand froze in place."
            s "What was that?"
            "My mind went blank."
            "Did I just..?"
            "Out {i}loud!?{i}"
            p "I... uh..."
            s close2 knowing "You like this?"
            "I felt my face get hotter and hotter."
            if fighter > 0:
                p "It was just warm, okay!?"
                p "You- you've been fucking... stabbing me! Drilling a hole in my fucking knee!"
                p "So it's nice when... {size=15}something doesn't hurt.{/size}"
            else:
                p "I don't know- I... It just..."
                p "{size=15}It just felt nice...{/size}"
            s close2 chillsmirk "So you want more?"
            show strade close2 interested
            p "I didn't say that!"
            "He dragged the blood-soaked towel down my face and neck."
            s close2 chillsmirk "I think you did."
            play music torture3 fadeout 0.5 fadein 0.5
            if sex:
                show strade close2 touch knowing
                "He tossed the paper towel and firmly palmed my chest."
                "The quick and rough movement made me gasp in surprise."
                s close2 touch "Sometimes, sounds say a lot more than words."
            else:
                show strade close2 touch knowing
                "He abandoned the paper towel and positioned his hands on my shoulders."
                s close2 touch "Sounds can say more than words sometimes~"
                "He rubbed my shoulders as he spoke."
            "I felt like loose wires were sparking in my brain."
            "What the hell is going on!?"
            "His hands were so rough and warm."
            if sex:
                "Even with my body hurting so much..."
                "It began to feel... Confusing."
            else:
                "Even with him rubbing the shoulder above the hole he drilled..."
                "The pain is... confusing..."
            s close2 thinking "Can't do much with you on the pole like that... but..."
            s close2 warm "You were {i}so good{/i} for me, before."
            "{nw}"
            if knife:
                show screen knifeattack("success",placement="side")
            hide strade with quickdissolve
            show strade grabbing armsdown with quickdissolve
            "He shuffled closer to me and closed the gap between our bodies."
            show strade grabbing armsdown chill
            if sex:
                "His hand slid down my body slowly."
                "He wasn't rough... but he certainly wasn't gentle either."
                "As his hand moved lower, I started to breathe faster."
            else:
                "His hands slid down my sides and around to my back."
            p "Wh-"
            p "What are you doing?"
            "I gulped, embarrassed of the waver in my voice."
            if sex:
                s "I can feel your heart {i}pounding{/i}~"
                "His fingers dipped inside the top of my underwear and I jerked reflexively." with vpunchtiny
                s grabbing armsdown question "Shy?"
                if fighter > 0:
                    p "Shy!? Your hand is in my AH-"
                else:
                    p "Wh- What do you meAH-"
                show strade grabbing armsdown horny
                "His hand was suddenly firmly between my legs, cupping my sensitive flesh." with vpunchtiny
                "The sudden wave of conflicting feelings paralyzed me."
                s grabbing armsdown sadistic "Oh, that is a {i}cute{/i} reaction."
                "He started to move his fingers gently, and I couldn't stop myself from squirming."
                "I felt like my face was on fire."
                "What the hell is he doing!?"
                "My body was responding in ways I was NOT ready to deal with."
                if fighter > 0:
                    "Squirming wasn't going to stop him."
                    "I tried clenching my jaw and ignoring him."
                else:
                    "I started trembling slightly."
                    "There was so much pain, and fear, and... other things."
                show strade grabbing armsdown horny
                "His whole body was starting to move with his hand against me."
                "His panting in my ear..."
                "His hand moving against me so surely..."
                "Even the smell of him."
                "I couldn't concentrate."
                "Why!? Why!?"
                "I had started panting too at some point."
                "The pain and terror were all still there, but it was like seeing them from another angle."
                "He moved against me, harder now." with vpunchtiny
                "My will broke with a moan."
                show strade grabbing armsdown question
                "He let out of a huff of amusement."
                s grabbing armsdown sadistic "You know..."
                s "In French... ah... they sometimes call it {i}'the little death'{/i}."
                p "Wh... uh?"
                "I wasn't in control anymore. My body bucked against his hand."
                show strade grabbing armsdown horny
                "He squeezed me and I saw sparks."
                p "AaAH!?"
                show strade grabbing armsdown clench
                camera:
                    linear 0.5 blur 50
                    linear 3.0 blur 0
                "Every insane sensation I had been feeling rushed into me like a waterfall."
                "He rubbed me inside my underwear mercilessly as waves of orgasm tore through my body."
                show strade grabbing armsdown sadistic
                "As they finally started to fade, the reality of the situation started coming back into focus."
                "He laughed against me as he slowly withdrew his hand."
                if sexcg:
                    show strade grabbing armsdown lick
                else:
                    show strade grabbing armsdown horny
                "I watched him raise his hand, slick with my essence, to his mouth."
                "He licked it from his fingers..."
                "And somehow, irrationally, I felt like he had taken something more important from me."
                if sexcg:
                    s grabbing armsdown lickchill "I don't really agree."
                else:
                    s grabbing armsdown chill "I don't really agree."
                "I stared at him, utterly dumbfounded."
                p "... What?"
                s grabbing armsdown chill "The little death."
                s grabbing armsdown question "Doesn't get much more alive than that, I think."
                show strade grabbing armsdown chill
                if meme:
                    p "Maybe the real little death was the friends we made along the way."
                    s grabbing armsdown laugh "Bahaha!"
                    show strade grabbing armsdown chill
                else:
                    "He shrugged casually, as if he hadn't just handfucked me and licked his fingers."
                "I couldn't decide if he was the insane one, or if I was."
                $ stat_sanity -= 10
                "Maybe we both are. Maybe he made me insane like him."
                s "{nw}"
                $ stat_love += 10
                s grabbing armsdown warm "I'm starting to like you... a lot."
                "{nw}"
                if strade_love >= 100:
                    jump lovedeath
                hide strade with quickdissolve
                show strade close2 chill:
                    yalign 0.0
                with quickdissolve
                play music suspensestrade fadeout 0.5 fadein 0.5
                "I hardly noticed him moving again."
            else:
                s grabbing armsdown "Your heart is {i}pounding{/i}~"
                "His whole body was against mine..."
                show strade grabbing armsdown chill:
                    easein 0.5 xcenter 0.3
                show basement:
                    yalign 0.4
                    easein 0.5 xcenter 0.4
                "He rubbed the side of his face against mine."
                "So close I could smell his sweat and hair."
                "Every motion he was making was gentle and affectionate."
                "Yet... my mind was screaming about the muscles pressed against my body."
                "The brutal violence they were capable of."
                "The holes in my body still burning and oozing blood."
                "My body however, relaxed against him."
                "I could feel his heartbeat too... just as wild as mine."
                s "{nw}"
                if meme:
                    s grabbing armsdown relaxed "Sometimes it's nice with the sex toggle turned off."
                    p "Huh?"
                $ stat_love += 10
                s grabbing armsdown warm "I'm starting to like you... a lot."
                if strade_love >= 100:
                    jump lovedeath
                "I could feel the rumble of his chest as he spoke."
                "His change in tone paralyzed me like the headlights of a truck."
                show strade grabbing armsdown relaxed
                "As he took in a deep breath and sighed it out, I couldn't help but relax as well."
                "Something inside me stopped fighting."
                $ stat_sanity -= 10
                "Maybe it's a waste of time to make sense of him."
                "The violent sparking in my brain was turning to static."
                hide strade with quickdissolve
                show basement:
                    yalign 0.4
                    easein 0.2 xcenter 0.5
                pause 0.2
                show strade close2 chill:
                    yalign 0.0
                with quickdissolve
                play music suspensestrade fadeout 0.5 fadein 0.5
                "He squeezed me tightly, then let go."
    hide screen knifeattack
    s close2 lookdown "Oh!"
    s close2 pensive "I forgot your bandages!"
    show strade close2 thinking
    "He grabbed another paper towel."
    s close2 pensive "I shouldn't get distracted so easily, haha!"
    "I couldn't sort the confusing mess in my head."
    show strade close2 concentrating
    "As he carefully dabbed the blood off my wounds, I slipped further into the murk of my mind."
    "He wrapped my arm and knee in clean gauze as I stared blankly."
    "Then he shattered my malaise with a single sentence."
    $ stat_sanity -= 5
    s close2 knowing "You're not going to be able to walk properly anymore."
    if sanity <= 0 or health <= 0:
        jump healthsanitydeath
    "He said it in the same tone he used to comfort me."
    "But the reality of it hit me like a brick."
    s close2 interested "Well, you probably won't leave this basement anyway!"
    "I remembered where I was and what he said he was going to do."
    if crier > 1:
        "Silent tears ran down my face."
    else:
        "I stared in horrified silence."
    s close2 smile "But there's no need to worry about that yet, right?"
    "He waited a moment for an answer he wouldn't get."
    s close2 knowing "Anyway, I can see you're tired."
    s close2 warm "I'll let you get some rest!"
    "{nw}"
    hide strade with quickdissolve
    show basement:
        easein 0.5 yalign 0.5
    stop music fadeout 0.5
    "I barely noticed him leave."
    play sound "audio/sfx_door_close.ogg"
    show basement dark
    "I felt like I was drowning in my thoughts."
    "A thousand different things, but I couldn't make sense of any of them."
    "Just dark water in my mind."
    "Pulling me under."
    play music basementmusic fadein 0.5
    if crier > max(lover, fighter):
        "I couldn't hold my composure anymore."
        "I began to sob."
        "Quietly at first, but then louder."
        "I didn't care if he heard me."
        "All the terror, humiliation, confusion, and anger wracked me with wail after wail."
        "I cried for everything that happened, and everything that was going to happen."
        "I mourned the rest of my life that I probably wasn't going to experience."
        "Eventually, I felt like there wasn't much left."
        "My chest was soaked and my eyes felt like bullet-holes."
        if bound:
            "I resented my bindings for not letting me at least wipe my face."
    if lover > max(crier, fighter):
        "I couldn't stop thinking about him."
        "His warm skin on mine..."
        "I shook my head." with hpunchtiny
        p "I'm obviously going crazy."
        p "Anybody would go crazy like this."
        "Would he laugh at me for thinking about him still..?"
        "I bet he would."
        "I groaned in frustration."
        "I imagined him upstairs."
        "Sitting on a couch. Microwaving leftovers."
        "Upstairs..."
        "Might as well be the moon."
        "I'll never be up there with him."
        "I'm gonna die down here."
        "I shook my head again, harder." with hpunch
        "None of this is helping."
    if fighter > max(crier, lover):
        "I shook my head."
        "No. This isn't complicated."
        "That fucking bastard did this to me!"
        "I jerked forward and immediately winced."
        "My body..."
        "I'm gonna make him pay for everything he did to me."
        "I tried to imagine him with fear in his eyes."
        "With a pang of frustration, I realized I couldn't."
        "Doesn't matter."
        "I'll find out."
        p "You hear that fucker?"
        "I knew that no one could hear my thoughts. I didn't care."
        p "I'm gonna kill you!"
        "Now that I was letting it out, the rage bubbled up inside me."
        "I screamed wordlessly at the ceiling." with vpunchtiny
        "As soon as silence fell again, I felt a spike of fear."
        "Would he come back down?"
        "I listened and waited."
        "But, it seemed he wouldn't."
    show basement dark:
        easein 0.3 yalign 0.8
    "I let out a defeated sigh."
    jump night2


label day2_hammer:
    $ _skipping = True
    $ day2choice = "hammer"
    p "The hammer!{w=1}{nw}"
    p "I pick... the hammer.{w=2}{nw}"
    show black onlayer overlay:
        alpha 0
        linear 0.2 alpha 1.0
    pause 0.2
    play music torture1 fadeout 0.5 fadein 0.5
    hide strade hammerdrill onlayer inyourface
    hide basement onlayer back
    show basement
    show strade hammerchoice
    show black onlayer overlay:
        linear 0.5 alpha 0.0
    pause 0.5
    hide black onlayer overlay
    s "Really?"
    s "The analog option, eh?"
    s hammerinterested "It is a little more personal, isn't it?"
    show strade hammerchoice
    "He played with the hammer, testing its weight in his hand."
    s hammerinterested "No machines... Just us."
    "{nw}"
    hide strade with quickdissolve
    pause 0.2
    if meme:
        show strade turnedaround meme with quickdissolve
    else:
        show strade turnedaround with quickdissolve
    "As he leisurely put the drill back behind him, I wondered if I made the right choice."
    "He could still do anything with a hammer."
    "He could kill me."
    hide strade with quickdissolve
    show basement:
        easein 0.2 yalign 0.6
    pause 0.2
    show strade close2 hammer with quickdissolve
    "He crouched down in front of me, holding the hammer."
    s close2 hammer thinking "It's more... Ahh... What's the word?"
    s "Close? ... No."
    show basement:
        easein 0.2 yalign 0.4
    show strade close2 hammer thinking:
        easein 0.2 yalign 0.0
    pause 0.2
    s close2 hammer interested "Intimate!"
    s close2 hammer smile "It's more intimate."
    "I kept my mouth shut."
    show strade close2 hammer
    "I wasn't too thrilled with what he was saying..."
    "But I definitely preferred him talking to whatever he planned to do with that hammer."
    s close2 hammer chill "I gave your legs a lot of attention yesterday."
    s close2 hammer "Why don't we start with your arm today?"
    "I tried to duck my arm away from him, but as usual, the pole kept me firmly in place." with vpunchtiny
    show basement:
        easein 0.2 yalign 0.6
    show strade close2 knowing:
        easein 0.2 yalign 1.0
    pause 0.2
    "He revealed a small handful of nails before positioning one over the meat of my bicep."
    "Part of me prayed he was joking."
    "\"He wouldn't, he wouldn't.\" I lied to myself."
    show basement:
        easein_expo 0.5 yalign 0.4
    show strade close2 hammerup:
        easein_expo 0.5 yalign 0.0
    pause 0.5
    "Even as he raised the hammer, even as the stitches in my legs throbbed."
    $ stat_sanity -= 2
    $ stat_health -= 1
    show basement:
        easeout 0.15 yalign 0.6
    show strade close2 hammerup sadistic:
        easeout 0.15 yalign 1.0
    play music torture2 fadeout 0.2 fadein 0.2
    pause 0.15
    show black
    if meme:
        play sound "audio/sfx_bonk.ogg"
    else:
        play sound "audio/sfx_hammer.ogg"
    "The hammer crashed down, driving the nail into my skin and shattering my desperate doubt." with vpunch
    show basement:
        easein_expo 0.5 yalign 0.4
    show strade close2 hammerup:
        easein_expo 0.5 yalign 0.0
    hide black with eyedissolve_open
    "The shock and force of the impact were so strong, I didn't make a sound."
    show strade close2 hammerup interested
    "But my silence wouldn't last."
    if meme:
        show basement:
            easeout 0.15 yalign 0.6
        show strade close2 hammerup sadistic:
            easeout 0.15 yalign 1.0
        pause 0.15
        play sound "audio/sfx_hammer2.ogg"
        show black with vpunch
        hide strade
        pause 0.5
        s scream "AHHHH!"
        show strade close2 sheepish behind black
        show basement:
            easein_expo 0.5 yalign 0.4
        show strade close2 sheepish:
            easein_expo 0.5 yalign 0.0
        hide black with eyedissolve_open
        p "What happened!?"
        s close2 sheepish2 "I hit my thumb..."
        p "Aw man. Are you okay?"
        s close2 pensive "Yeah, I think I'm alright."
        p "You wanna take a break?"
        s close2 warm "No, no. Let's keep going."
        show strade close2 hammerup interested
        p "Wait, just a sec-"
    $ stat_sanity -= 2
    $ stat_health -= 1
    show black
    if meme:
        play sound "audio/sfx_bonk.ogg"
    else:
        play sound "audio/sfx_hammer2.ogg"
    "Another blow drove the nail deeper." with vpunch
    if sanity <= 0 or health <= 0:
        jump healthsanitydeath
    "This time I bit down on a scream."
    hide black with eyedissolve_open
    show basement:
        easein 0.5 yalign 0.6
    show strade close2 hammerup:
        easein 0.5 yalign 1.0
    pause 0.5
    "I couldn't stop myself from looking down at it."
    "The nail was barely sticking out. It was almost entirely inside me."
    show basement:
        easein 0.2 yalign 0.4
    show strade close2 hammerup:
        easein 0.2 yalign 0.0
    s close2 hammerup interested "Well?"
    "He revealed another nail."
    camera:
        linear 0.5 blur 30
        linear 2.0 blur 0
    "I groaned in protest, unable to form my thoughts into words."
    "He aimed it beside the first one and positioned the hammer."
    s close2 hammerup chillsmirk "How do you feel?"
    show strade close2 hammerup lookdown
    pause 0.2
    show black
    $ stat_sanity -= 2
    $ stat_health -= 1
    if meme:
        play sound "audio/sfx_bonk.ogg"
    else:
        play sound "audio/sfx_hammer.ogg"
    "The punching force and pain shook my body like a wave." with vpunch
    "He moved with perfect sureness and precision."
    "Like a well-oiled machine."
    show strade close2 question:
        yalign 1.0
    show basement:
        yalign 0.6
    camera:
        blur 50
        linear 1.0 blur 0
    hide black with eyedissolve_open
    s "Do you regret picking the hammer?"
    p "I-"
    show basement:
        easein 0.2 yalign 0.4
    show strade close2 hammerup lookdown:
        easein 0.2 yalign 0.0
    pause 0.75
    $ stat_sanity -= 2
    $ stat_health -= 1
    show black
    if meme:
        play sound "audio/sfx_bonk.ogg"
    else:
        play sound "audio/sfx_hammer2.ogg"
    "My thought became a scream as another ruthless blow drove the nail deep into my arm." with vpunch
    "He laughed."
    camera:
        blur 50
        linear 1.0 blur 20 zoom 1.05
        linear 0.5 blur 50 zoom 1.0
        linear 3.0 blur 0
    show black:
        alpha 1.0
        linear 2.0 alpha 0.0
    show strade close2 hammerup chillsmirk
    "He seemed to enjoy my inability to talk."
    show strade close2 hammerup chillsmirk:
        easeout 0.5 yalign 0.5
        easein 2.0 yalign 0.0
    show basement:
        easeout 0.5 yalign 0.5
        easein 2.0 yalign 0.4
    "I slumped against the pole as pain kept washing over me." with vpunchtiny
    show strade close2 hammerup sadistic
    "Some tiny part of me was relieved. I didn't want to answer him anyway."
    $ stat_sanity -= 2
    $ stat_health -= 1
    show black:
        alpha 1.0
    if meme:
        play sound "audio/sfx_bonk.ogg"
    else:
        play sound "audio/sfx_hammer2.ogg"
    "His hand kept producing nails, and his hammer kept driving them in." with vpunch
    $ stat_sanity -= 2
    $ stat_health -= 1
    if meme:
        play sound "audio/sfx_bonk.ogg"
    else:
        play sound "audio/sfx_hammer2.ogg"
    "Again," with vpunch
    $ stat_sanity -= 2
    $ stat_health -= 1
    if meme:
        play sound "audio/sfx_bonk.ogg"
    else:
        play sound "audio/sfx_hammer.ogg"
    "And again." with vpunch
    if sanity <= 0 or health <= 0:
        jump healthsanitydeath
    show strade close2 lookdown
    show black:
        alpha 1.0
        linear 2.0 alpha 0.0
    camera:
        linear 0.2 blur 20
        linear 1.0 blur 0
    "Until, he took one last nail from his palm."
    "Except... It wasn't a nail."
    s close2 chillsmirk "Looks like I made a mistake."
    show strade close2 screw:
        easein 0.5 yalign 1.0 xcenter 0.6
    show basement:
        easein 0.5 yalign 0.6 xcenter 0.6
    "He held it up to me."
    if knife:
        show screen knifeattack("failure",placement="side")
    "A screw. A thick, metal screw."
    show strade close2 lookdown:
        easein 0.2 yalign 0.0 xcenter 0.5
    show basement:
        easein 0.2 yalign 0.4 xcenter 0.5
    "He held the screw's point up to my arm."
    "Then he dragged it over my skin in slow, lazy circles."
    "Even the gentle touch felt like fire on my abused arm."
    s "So..."
    s close2 "Where should I put this?"
    hide screen bar_HP
    hide screen bar_sanity
    menu:
        "\"Please, no...\"":
            $ talker += 1
            $ crier += 1
            hide screen knifeattack
            s close2 laugh "Haha!"
            s close2 knowing "That's not an answer!"
            "I let out a defeated sigh as I felt a drop of blood run down my arm."
        "\"JUST STOP!!!\"":
            $ fighter += 1
            $ lover -= 1
            hide screen knifeattack
            s close2 interested "But we're just getting started!"
            show strade close2 knowing
            "I thrashed against his touch, but all it did was agitate the nails lodged in my body." with hpunchtiny
            "Blood started running down my arm."
        "\"Wherever you want.\"":
            $ fighter -= 1
            $ lover += 1
            $ crier -= 1
            hide screen knifeattack
            "I mumbled my reply."
            "I didn't have it in me to fight back."
            s close2 question "Tired already?"
            s close2 knowing "I'll have to wake you up then..."
        "\"Why don't you shove it up your ass!?\"":
            $ joker += 1
            $ crier -= 1
            hide screen knifeattack
            if joker <= 1 and not joker_surprise:
                $ joker_surprise = True
                call mercurial_checker from _call_mercurial_checker_14
                $ joker = 1
                show strade close2 laugh
                "He paused for a second before cracking into a hearty laugh."
                s close2 interested "You have a surprising sense of humour!"
                s close2 knowing "Very exciting..."
            else:
                show strade close2 laugh
                "He laughed in reply."
                s close2 knowing "I know I can count on you for a laugh!"
        "Ignore him":
            $ talker -= 1
            $ crier -= 1
            hide screen knifeattack
            show strade close2 question
            "I stared dully ahead."
            if talker < -5:
                jump quietdeath
            show strade close2 thinking
            "There's no point in playing this game."
            "He's just going to do whatever he wants anyway."
    s close2 interested "Oh! I got an idea."
    show strade close2 lookdown
    "He lifted the screw away and placed it over my knee instead."
    if brokenleg:
        s "Don't worry, I'll be nice!"
        s close2 "I'll put it in the leg you already ruined~"
    else:
        s "I should make sure you can't run."
        s close2 "Just in case~!"
    "The thought made my stomach lurch."
    "I squirmed, moving my knee away-"
    if knife:
        if sanity < 20 and fighter > 3:
            "I couldn't think straight."
            "The knife burned beneath me."
            "I won't let him hurt me anymore!"
            "I gripped it and lunged"
            jump knifeattackfailure2
        show screen knifeattack("failure",placement="side")
    show basement:
        easein 0.2 yalign 0.6
    show strade close2 concentrating:
        easein 0.2 yalign 1.0
    "Until he grabbed it roughly and moved his own knees to cage it in place." with hpunchtiny
    show strade close2 smile
    p "No!"
    show basement:
        easein 0.2 yalign 0.4
    show strade close2 hammerup:
        easein 0.2 yalign 0.0
    "He held the screw over my kneecap like a nail and readied the hammer."
    p "STOP! DON'T!!!"
    hide screen knifeattack
    hide screen bar_HP
    hide screen bar_sanity
    menu:
        "Dodge":
            $ fighter += 1
            "Every muscle in my body strained, trying to get my knee away." with hpunchtiny
            show strade close2 hammerup sadistic2:
                easein 0.2 yalign 1.0
            show basement:
                easein 0.2 yalign 0.6
            pause 0.2
            $ stat_sanity -= 2
            $ stat_health -= 10
            hide black
            show black
            show effect_bloodsplatter onlayer transient
            if meme:
                play sound "audio/sfx_bonk.ogg"
            else:
                play sound "audio/sfx_impact_bone.ogg"
            "The force of his hammer blow drove the screw to messily tear my knee apart." with vpunch
        "Relax":
            $ fighter -= 1
            "I tried to accept my fate and let go of the tension in my body."
            show strade close2 hammerup sadistic2:
                easein 0.2 yalign 1.0
            show basement:
                easein 0.2 yalign 0.6
            pause 0.2
            $ stat_sanity -= 10
            $ stat_health -= 2
            hide black
            show black
            show effect_bloodsplatter onlayer transient
            if meme:
                play sound "audio/sfx_bonk.ogg"
            else:
                play sound "audio/sfx_impact_bone.ogg"
            "The force of his hammer blow drove the screw precisely into my knee joint." with vpunch
        "Stop looking":
            $ fighter -= 1
            $ crier -= 1
            hide black
            show black with eyedissolve_close
            "I quickly shut my eyes."
            "I couldn't watch any more; my body was trembling."
            "I heard him breathing."
            "Then a quiet chuckle."
            "I cowered and waited for the hammer to fall."
            "I could {i}hear{/i} his grip on the hammer shift."
            "What is he waiting for!?"
            $ stat_sanity -= 15
            "I couldn't stand it."
            hide black
            show strade close2 hammerup chillsmirk:
                yalign 0.0
            show basement:
                yalign 0.4
            with eyedissolve_open
            pause 0.5
            show strade close2 hammerup sadistic2:
                easein 0.2 yalign 1.0
            show basement:
                easein 0.2 yalign 0.6
            pause 0.2
            $ stat_sanity -= 10
            $ stat_health -= 2
            show black
            if meme:
                play sound "audio/sfx_bonk.ogg"
            else:
                play sound "audio/sfx_impact_bone.ogg"
            show effect_bloodsplatter onlayer transient
    "My scream came out like a howl at the ceiling."
    if sanity <= 0 or health <= 0:
        jump healthsanitydeath
    "I didn't hear him panting, or see him raise the hammer."
    $ stat_sanity -= 2
    $ stat_health -= 1
    show effect_bloodsplatter_thick onlayer transient
    if meme:
        play sound "audio/sfx_bonk.ogg"
    else:
        play sound "audio/sfx_hammer.ogg"
    "I just felt my knee shatter under the second blow." with vpunch
    show strade close2 hammerup sadistic:
        easein 0.2 yalign 0.0
    show basement:
        easein 0.2 yalign 0.4
    hide black with dissolve
    s "I didn't think it would go in..."
    s "But... Haaa..."
    s close2 hammerup sadistic2 "'Where there's a will there is a way', right?"
    show strade close2 hammerup sadistic2:
        easein 0.1 yalign 1.0
    show basement:
        easein 0.1 yalign 0.6
    pause 0.2
    show black
    $ stat_sanity -= 2
    $ stat_health -= 1
    if meme:
        play sound "audio/sfx_bonk.ogg"
    else:
        play sound "audio/sfx_hammer2.ogg"
    "The third blow wedged the screw fully into my body." with vpunch
    "My screams and garbled protests were all blurring together."
    if sanity <= 0 or health <= 0:
        jump healthsanitydeath
    "My entire leg throbbed and my knee was already starting to swell."
    show strade close2 lookdown:
        easein 0.2 yalign 0.0
    show basement:
        easein 0.2 yalign 0.4
    camera:
        blur 50
        linear 2.0 blur 0
    hide black with dissolve
    "He finally put the hammer down and put his hands on my leg around my knee."
    "I groaned as he rubbed his hands around the injury."
    s "It looks kind of funny like that..."
    s close2 chill "Like you have a battery terminal."
    show strade close2 interested
    "His hands froze."
    s "{i}Oh{/i}."
    hide strade with quickdissolve
    show basement:
        easein 0.2 yalign 0.5
    pause 0.2
    "As he stood up, I began to panic."
    if meme:
        show strade turnedaround meme with quickdissolve
    else:
        show strade turnedaround with quickdissolve
    if fighter > 1:
        p "You have to be KIDDING me!"
        p "There's NAILS in my arm!"
        p "You fucking {b}bastard!{/b}" with vpunchtiny
    else:
        p "No, wait!"
        p "You already... I..."
    "I could hardly think."
    "My entire body was already in so much pain."
    "As I watched him go through his cabinets yet again, I wondered if I would even survive this."
    "Maybe this will be what kills me."
    hide strade with quickdissolve
    show basement:
        easein 0.2 yalign 0.6
    pause 0.2
    show strade close2 battery with quickdissolve
    "He returned triumphantly, holding a box and cables."
    show strade close2 battery chill:
        easein 0.2 yalign 0.0
    show basement:
        easein 0.2 yalign 0.4
    s "This is a little experiment of mine."
    s "A car battery doesn't have enough voltage to hurt you much."
    s close2 battery chillsmirk "Normally."
    s close2 battery "But I made a few changes to this one."
    show strade close2 lookdown
    "He knelt down and tapped the screw sticking out of my knee, sending out a new shockwave of pain."
    s close2 concentrating "Only one terminal..."
    show strade close2 concentrating:
        easein 0.2 yalign 1.0
    show basement:
        easein 0.2 yalign 0.6
    "I looked down at myself."
    "My bleeding, broken heap of a body."
    s close2 "We'll have to be creative."
    $ stat_sanity -= 1
    $ stat_health -= 1
    play sound "audio/sfx_gore_wet.ogg"
    "I bit down on a whimper as he shoved the clamp into the stitches from my first night and closed the teeth on my flesh." with vpunchtiny
    "He attached the cables to the battery while humming a sickeningly cheerful tune."
    "I was sure I couldn't take any more, but I knew by now I had no choice."
    $ stat_sanity -= 1
    show strade close2 sadistic
    "He raised the other clamp and closed its jaws over the screw sticking out from between my bones." with vpunchtiny
    "Just the change of pressure had me clenching my teeth."
    show strade close2 chillsmirk:
        easein 0.2 yalign 0.0
    show basement:
        easein 0.2 yalign 0.4
    s "Are you excited?"
    "He turned a knob as he spoke."
    $ stat_sanity -= 1
    play ambient battery volume 0.2
    "The screw began to feel hot."
    $ stat_sanity -= 2
    $ stat_health -= 1
    show strade close2 smirk
    show black behind strade:
        alpha 0
        linear 0.5 alpha 0.2
    play ambient battery volume 0.4
    "He twisted the knob and the heat became a molten blade driven through the cartilage of my kneecap." with Shake((0, 0, 0, 0), 1.0, dist=2)
    show strade close2 manic
    show black behind strade:
        alpha 0
        linear 0.1 alpha 0.5
    camera:
        linear 0.1 zoom 1.05
        linear 0.2 zoom 1.0
    play ambient battery volume 1.0
    "I couldn't hold it anymore. I screamed as my leg began to seize." with Shake((0, 0, 0, 0), 3.0, dist=5)
    $ stat_sanity -= 5
    $ stat_health -= 5
    show basement:
        yalign 0.4
        linear 5.0 blur 50
    "The fire spread, and my veins filled with battery acid." with Shake((0, 0, 0, 0), 2.0, dist=3)
    show basement:
        yalign 0.4
        linear 3.0 blur 0
    camera:
        linear 3.0 blur 30
    show red:
        alpha 0
        linear 3.0 alpha 0.5
    "My scream cut off abruptly, I couldn't move anymore."
    if sanity <= 0 or health <= 0:
        jump healthsanitydeath
    "I just sat motionless as the metal lodged in my body boiled my blood."
    show strade close2 manic:
        easein 0.2 yalign 1.0
    show basement:
        easein 0.2 yalign 0.6
    pause 0.1
    show black zorder 2:
        alpha 1.0
    stop ambient fadeout 1.0
    stop music fadeout 1.0
    with eyedissolve_close
    $ store_health = health
    $ store_sanity = sanity
    $ stat_sanity -= 100
    $ stat_health -= 100
    camera:
        blur 0
    show basement:
        blur 0
    hide red
    if meme:
        "..."
        "I felt a gentle current around my ankles."
        "It was peaceful."
    else:
        "And then, everything stopped."
        "For one blissful moment, I felt absolutely nothing."
        "No more pain. No more time. No more heartbeat."
    play sound "audio/sfx_impact_thud.ogg" volume 0.25
    "Until something punched me in the chest." with vpunchtiny
    play sound "audio/sfx_impact.ogg" volume 0.25
    "Again." with vpunch
    play sound "audio/sfx_impact_thud.ogg"
    "And again." with vpunch
    show basement:
        yalign 0.4
    show strade close intense:
        blur 20
    show black as black2 behind strade
    hide black with eyedissolve_open
    "His face..."
    play sound "audio/sfx_clothing.ogg"
    "He leaned back and pushed on my chest again." with vpunchtiny
    $ stat_sanity = store_sanity
    $ stat_health = store_health
    show black as black2:
        linear 0.2 alpha 0.0
    camera:
        linear 0.1 zoom 1.05
        linear 0.2 zoom 1.0
    show strade close surprised:
        linear 0.1 blur 0
    play ambient basement fadein 0.5
    play music torture1 fadein 0.5
    "My mangled body sucked in a breath of air and started coughing, all without my consent."
    hide black2
    s "Ahh!"
    s close intense2 "There you go!!!"
    camera:
        linear 0.5 blur 30
        linear 2.0 blur 0
    "My chest... my whole body was hurting. Even the light hurt."
    camera:
        linear 0.1 zoom 1.1
        blur 0
    show black with eyedissolve_close
    "Suddenly his lips were fervently crashing into mine."
    "The mix of his overwhelming excitement and my lack of air made me feel drugged."
    camera:
        linear 0.1 zoom 1.0
    hide black with eyedissolve_open
    s close surprised "I think you really died there for a minute!"
    if lover > 2:
        "Did he just... kiss me? Did I imagine that?"
        "My lips were tingling."
    s "{nw}"
    $ stat_love += 10
    s close blush "I'm so glad you came back!"
    if strade_love >= 100:
        s "So glad..."
        jump lovedeath
    p "Hn... Nnn..."
    s close lookdown "I know... I couldn't help it."
    s close cut "You just looked so good, I went too far."
    show strade close
    camera:
        linear 0.5 blur 50
        linear 5.0 blur 0
    "I heard him speaking but I wasn't really listening."
    "I couldn't seem to put the words together."
    s close slutty "... -lean you up!"
    "{nw}"
    play music suspensestrade fadeout 0.2 fadein 0.2
    hide strade with quickdissolve
    show basement:
        easein 0.2 yalign 0.5
    "My head and limbs felt like they were made of lead."
    "Even the pain felt further away somehow."
    show basement:
        easein 0.2 yalign 0.6
    pause 0.2
    show strade close2 with quickdissolve
    camera:
        linear 0.5 blur 30
        linear 1.0 blur 0
    show black:
        alpha 0.0
        linear 30.0 alpha 0.8
    play sound "audio/sfx_gore_wet.ogg"
    "I watched him pull a nail slowly from my skin."
    "I viewed my skin and blood clinging to the nail with all the interest of watching a bug crawl across pavement."
    "He pulled the rest out as my head drooped to my chest."
    "Until his fingers closed over the head of the screw."
    "I could just barely make out my knee now, and the colours suggested charring along with all the trauma."
    s close2 sadistic "This one might hurt~"
    "I watched passionlessly as he pulled the metal from burnt flesh."
    "It didn't hurt at all."
    s close2 thinking "..."
    s "Hmm, that's more damage than I expected."
    "Everything seemed further and further away."
    s close2 "You definitely won't be walking on this any time soon!"
    "I felt like I was under a layer of cloth..."
    "Or maybe sinking... Under water."
    "The last thing I saw was bandages being wrapped around my leg."
    stop music fadeout 3.0
    stop ambient fadeout 3.0
    scene black with eyedissolve_close
    show pitchblack onlayer screens zorder 200 with quickdissolve
    pause 2.0
    hide pitchblack onlayer screens with quickdissolve
    play ambient basement fadein 0.5
    "Pain found me in my sleep before consciousness did."
    scene basement dark:
        yalign 1.0
        easein 1.0 yalign 0.5
    with eyedissolve_open
    "I opened my eyes and drew in a breath of discomfort."
    "How long was I out for?"
    jump night2

label day2_both:
    $ _skipping = True
    show black onlayer overlay:
        alpha 0
        linear 0.2 alpha 1.0
    pause 0.2
    hide strade hammerdrill onlayer inyourface
    hide basement onlayer back
    show basement
    show strade bothchoice
    play music torture1 fadeout 0.5 fadein 0.5
    show black onlayer overlay:
        linear 0.5 alpha 0.0
    pause 0.5
    hide black onlayer overlay
    s "Nothing?"

    s bothknowing "I thought you would like to have a little control!"
    s "But I was wrong, wasn't I?"
    s bothmeansmirk "You don't... want any control."
    if fighter > 1:
        p "I'm not playing your stupid fucking game!"
        if meme:
            s bothknowing "... Yes you are."
            s bothmeansmirk "You clearly are. See? It says right there. YKMET Strade."
            p "Stop fucking with me!"
        else:
            p "We both know you're going to- to hurt me all you want."
            p "... And kill me."
            p "So stop fucking with me and just do it!"
    else:
        "A hot flush crept up my cheeks."
        "I didn't want to answer."
    if knife:
        show screen knifeattack("failure",placement="side")
    hide strade with quickdissolve
    show basement:
        easein 0.2 yalign 0.4
    pause 0.2
    show strade close slutty with quickdissolve
    "He laughed and knelt down next to me."
    s "Okay."
    play sound "audio/sfx_bowed_sting.ogg"
    if achievement.has("ach_both") != True:
        $ persistent.ach_both = True
        $ achievement.grant("ach_both")
        $ renpy.notify("{image=diamond} Achievement Unlocked: BOTH")
        init:
            $ achievement.register("ach_both")
            $ achievement.sync()
            $ renpy.save_persistent()
            if persistent.ach_both == True and achievement.has("ach_both") != True:
                $ achievement.grant("ach_both")
                $ achievement.register("ach_both")
                $ achievement.sync()
    s close sadistic "I'll use both, then."
    hide screen bar_HP
    hide screen bar_sanity
    menu:
        "\"Wait! I choose the hammer!\"":
            hide screen knifeattack
            pass
        "\"Wait! I choose the drill!\"":
            hide screen knifeattack
            pass
        "Remain silent":
            hide screen knifeattack
            jump day2combo
    s close laugh "Haha!"
    $ stat_love += 5
    s close slutty "It's too late now."
    if strade_love >= 100:
        s close blush "Actually..."
        jump lovedeath
    s close surprised "You missed your chance!"
    label day2combo:
    s close lookdown "... Let's start with the drill."
    "{nw}"
    show strade close drill with quickdissolve
    play sound "audio/sfx_drill.ogg"
    "He held it in front of me and pulled the trigger, demonstrating its power."
    show strade close lookdown_manic
    "I flinched, but he barely noticed."
    s "I've given your legs a lot of attention..."
    s close drill lookdown_smirk "Maybe this time... hmm..."
    show strade close touch sadistic with quickdissolve
    "He aimed the point of the drill at me."
    "I watched the metal bit hover over various parts of my body."
    "I was paralyzed, barely willing to breathe."
    show strade close knifemouth deep
    "He tapped my arm with the drill."
    s close knifemouth deep2 "I think it's time I played with your arm~"
    if knife:
        show screen knifeattack("failure",placement="side")
    hide strade with quickdissolve
    show strade grabbing sadistic with quickdissolve
    "He pressed the blunt, motionless tip into my bicep with bruising force."
    play music torture2 fadeout 0.2 fadein 0.2
    s grabbing "Are you ready?"
    p "N-"
    hide screen knifeattack
    $ stat_health -= 5
    $ stat_sanity -= 10
    show strade grabbing manic
    play sound "audio/sfx_drill_wet.ogg"
    show effect_bloodsplatter_thick onlayer transient
    show red behind strade:
        alpha 0
        linear 0.2 alpha 0.5
    "In the next moment, noise and pain exploded like a bomb in my mind." with hpunchtiny
    "Blood splattered my face as the bit shredded the skin and muscle of my bicep."
    "My scream outlasted the whirr of the drill."
    show red behind strade:
        linear 2.0 alpha 0.0
    "As that died too, I realized that he had also been yelling with me."
    if sanity <= 0 or health <= 0:
        jump healthsanitydeath
    "He was trembling with excitement, and I could feel it through the metal deep in my arm."
    s grabbing clench "More..."
    if knife:
        show screen knifeattack("failure",placement="side")
    "He pulled out the bit and pressed the bloody tip to my skin just a bit lower on my arm."
    if fighter > 0:
        p "STOP!!!"
    else:
        p "No! No more! PLEASE!"
    s grabbing sadistic "You had a chance to control this~"
    show strade grabbing warm
    "He reached out to caress my cheek with his free hand."
    if lover > 2:
        "I was shaking under his hand, but the touch somehow calmed me a little."
    elif fighter > 1:
        show strade grabbing chill
        "I jerked my face away, trying to escape his touch." with hpunchtiny
    else:
        "I gulped and stared ahead."
    s grabbing "But you were too scared."
    s grabbing chill "And now..."
    $ stat_sanity -= 5
    s grabbing sadistic "You have to deal with the consequence of that."
    hide screen knifeattack
    $ stat_health -= 5
    show red behind strade:
        alpha 0
        linear 0.2 alpha 0.5
    play sound "audio/sfx_drill_wet.ogg"
    show effect_bloodsplatter onlayer transient
    show strade grabbing clench
    "He pulled the trigger and I was again enveloped in total agony." with hpunchtiny
    if sanity <= 0 or health <= 0:
        jump healthsanitydeath
    "I couldn't stop from thrashing like an animal."
    "Even though all it did was make the damage worse."
    show red behind strade:
        linear 2.0 alpha 0.0
    show strade grabbing sadistic
    "Finally, the drill died down."
    show strade grabbing chill
    if crier > 0:
        "As soon as I stopped screaming, I was wracked with a sob."
    "My arm was throbbing so painfully, it felt like my fingertips were broken."
    hide strade with quickdissolve
    show strade close lookdown with quickdissolve
    "I watched in horror as the drill bit slid out of my body and released a well of blood."
    s close slutty "I never quite got to the bone."
    "I couldn't seem to make sense of his words."
    "I tried to put together the sounds in my head like an impossible puzzle."
    s close surprised "Let's switch gears!"
    show strade close slutty
    "I watched him thrust a clenched fist in front of me."
    "It opened and revealed... nails."
    "I wanted to beg, to scream. But I couldn't seem to put my own words together."
    "All that came out was a garbled mess of panic."
    show strade close lookdown
    "He plucked a nail from the group, then held it over my bleeding arm."
    "The bulging, swollen mess of my bicep flinched, but my bound wrists kept it firmly in place."
    p "N... n-n..."
    $ stat_health -= 1
    $ stat_sanity -= 2
    show strade close cut
    play sound "audio/sfx_gore_wet.ogg"
    "He teased the edge of my frayed skin and pushed the tip of the nail into the wound slowly."
    show strade close intense
    "His entire body moved against me as he pushed the nail in, bit by bit."
    "By the sound of his shuddering breath, it was taking all of his effort to maintain control of himself."
    "I didn't bother trying to hold my own reactions back anymore."
    $ stat_health -= 1
    show strade close intense2
    "I moaned and cried out as he pushed the nail deeper."
    $ stat_health -= 1
    "Until the nail hit resistance- my bone, I assumed in a haze of terror."
    hide strade with quickdissolve
    show strade close2 hammerup:
        yalign 0.0
    with quickdissolve
    "I looked in his eyes, then saw him raising the hammer with his other hand."
    "I froze."
    "It was as if the ground opened underneath to swallow me."
    "The muscles in his arm flexed."
    $ stat_health -= 5
    $ stat_sanity -= 10
    show basement:
        easeout 0.15 yalign 0.6
    show strade close2 hammerup sadistic:
        easeout 0.15 yalign 1.0
    pause 0.15
    if meme:
        play sound "audio/sfx_bonk.ogg"
    else:
        play sound "audio/sfx_hammer.ogg"
    show effect_bloodsplatter onlayer transient
    show black
    "And the hammer came crashing down." with vpunch
    "It was like a firework exploded in my arm."
    "I shrieked until my throat was raw."
    if sanity <= 0 or health <= 0:
        jump healthsanitydeath
    "A kaleidoscope of fear and anger and thoughts I didn't even understand assaulted my consciousness."
    if knife:
        if sanity < 20 and fighter > 3:
            "I couldn't think straight."
            "The knife burned beneath me."
            "I won't let him hurt me anymore!"
            "I gripped it and lunged"
            jump knifeattackfailure2
        show screen knifeattack("failure",placement="side")
    show basement:
        easein_expo 0.5 yalign 0.4
    show strade close2 hammerup interested:
        easein_expo 0.5 yalign 0.0
    hide black with eyedissolve_open
    s "Come on, that was just one!"
    "'Just one'... {size=13}{i}'Just One'{/i}{/size}..."
    show strade close2 chill with quickdissolve
    "He revealed another nail."
    "And my thoughts became nothing more than shattered glass."
    hide screen knifeattack
    $ stat_health -= 1
    show strade close2 chillsmirk
    "Shards, filling my head and my veins as he leisurely pushed the second nail into the other bloody hole." with vpunchtiny
    show strade close2 hammerup interested with quickdissolve
    "Again, the hammer rose."
    show strade close2 hammerup sadistic2
    "Smeared with my blood."
    $ stat_health -= 5
    $ stat_sanity -= 10
    show basement:
        easeout 0.15 yalign 0.6
    show strade close2 hammerup sadistic:
        easeout 0.15 yalign 1.0
    pause 0.15
    show black
    if meme:
        play sound "audio/sfx_bonk.ogg"
    else:
        play sound "audio/sfx_hammer2.ogg"
    "And again, it smashed the nail into my body, driving two halves of my bone apart." with vpunchhard
    "I couldn't separate the noise in my head from the noise I was hearing or making anymore."
    "All of my senses reported a miasma of suffering."
    "And my brain had given up on sorting any of it."
    if sanity <= 0 or health <= 0:
        jump healthsanitydeath
    camera:
        blur 50
        linear 5.0 blur 0
    show black:
        alpha 1.0
        linear 5.0 alpha 0.0
    show basement:
        yalign 0.4
    show strade close2 knowing:
        yalign 0.0
    if brokenleg:
        s "-be nice..."
    else:
        s "-running around."
    "An alarm was going off in my head. He said something."
    p "... Huh?"
    if brokenleg:
        s close2 chillsmirk "I said 'I'll be nice'."
        s close2 chill "I'll put it in the leg you already ruined."
        "I still didn't understand what he was saying."
        "Put what..?"
        show strade close drill lookdown_smirk blood with quickdissolve
        "What does he-"
    else:
        s close2 chillsmirk "I said I can't let you be running around."
        s close2 chill "I know you've been good on that pole, but... just in case~"
        "I still didn't understand what he was saying."
        "I'm not running around."
        show strade close drill lookdown_smirk blood with quickdissolve
        "I'm not even-"
    "He was holding the drill again."
    s close drill blood "There was a screw mixed with my nails!"
    "He turned the drill and changed the bit with a strange, effortless grace."
    "I wondered if he was really moving like that, or if I was just going insane."
    show strade close2 lookdown with quickdissolve
    "He moved back, and positioned the screw over my kneecap."
    "It finally clicked for me."
    hide black
    if knife:
        if sanity < 20 and fighter > 3:
            if brokenleg:
                "He's gonna rip me apart."
            else:
                "He doesn't want me to be able to walk."
            "I couldn't think straight."
            "The knife burned beneath me."
            "I won't let him hurt me anymore!"
            "I gripped it and lunged"
            jump knifeattackfailure2
        show screen knifeattack("failure",placement="side")
    if brokenleg:
        "He's going to destroy my leg forever."
    else:
        "He doesn't want me to be able to walk."
    show strade close2 concentrating
    "He steadied the screw and pushed the point into my skin." with vpunchtiny
    hide screen knifeattack
    "I simply watched him."
    "Some part of me that should be screaming seemed to have broken."
    show strade close2 interested
    "He clicked the tip of the drill bit into the screw."
    $ stat_health -= 5
    $ stat_sanity -= 10
    show red behind strade:
        alpha 0.5
    show strade close2 sadistic
    show effect_bloodsplatter_thick onlayer transient
    play sound "audio/sfx_drill_bone2.ogg"
    "My scream filled the basement as he pulled the trigger." with vpunchtiny
    camera:
        linear 5.0 blur 50
    "The screw immediately tore apart my cartilage and wrenched my kneecap apart in ways it was never supposed to move."
    "I tasted blood."
    "I coughed and choked on my own scream, trying not to throw up."
    "My throat was being torn apart too."
    if sanity <= 0 or health <= 0:
        jump healthsanitydeath
    show basement:
        easein_bounce 0.8 yalign 0.6
    show strade close2 sadistic:
        easein_bounce 0.8 yalign 1.0
    show red:
        linear 0.5 alpha 0
    pause 0.15
    "I fell forward, my dead weight straining against my bonds."
    s close2 panting "Oh, no."
    s "Are you all out of jam, buddy?"
    hide red
    show black:
        alpha 0.0
        linear 3.0 alpha 1.0
    "His voice sounded like it was far away."
    "Like I was slipping under the surface of rising water."
    show basement:
        yalign 0.4
    pause 1.0
    show black:
        linear 1.0 alpha 0.0
    camera:
        linear 1.0 blur 0
    show strade grabbing armsdown chill
    "I felt him, close again, straddling me." with vpunchtiny
    "His hands crept over my skin."
    hide black
    if sex:
        s -chill warm "Come on... Stay awake."
        "He started feeling me, lower and lower."
        "Until he was cupping my ass and pulling me closer."
        if knife:
            label day2findknife:
            $ takeknife = True
            "His fingers seemed to be searching..."
            "My blood suddenly ran cold."
            stop music fadeout 0.5
            s grabbing armsdown lookdown_surprised "What's this?"
            "The knife. Oh god. The knife."
            s -lookdown_surprised lookdown "He pushed my thigh out of the way and dragged the blade out from under me." with hpunchtiny
            play music suspensestrade fadein 0.5
            hide screen bar_sanity
            hide screen bar_HP
            menu:
                "\"I'm sorry! I wasn't gonna do anything!\"":
                    $ fighter -= 1
                    $ crier += 1
                    show strade grabbing armsdown chill
                    "I stammered out apologies and curled in on myself as much as I could."
                "\"That was... there when I got here?\"":
                    $ joker += 1
                    if joker <= 1 and not joker_surprise:
                        $ joker_surprise = True
                        call mercurial_checker from _call_mercurial_checker_15
                        $ joker = 1
                        show strade grabbing armsdown laugh
                        "He laughed deeply." with vpunchtiny
                        s -laugh question "Is that a joke!?"
                        s "I admit, I'm surprised."
                        s -question warm "You've been hiding a sense of humour from me~"
                    else:
                        show strade grabbing armsdown laugh
                        "He laughed deeply." with vpunchtiny
                "Stay silent":
                    $ crier -= 1
                    show strade grabbing armsdown chill
                    "I held my mouth shut."
                    "There was no point in saying anything now."
                    "The situation was obvious and there was nothing I could do to get out of it."
            show strade grabbing armsdown lookdown
            "He withdrew the knife and flipped it into his grip."
            s "So... you were wandering around..."
            s "Which means..."
            show strade grabbing chill:
                truecenter
                easein 0.2 zoom 1.05
            play sound "audio/sfx_clothing.ogg"
            "He leaned in, reached behind me, and easily pulled off the loose tape around my wrists."
            show strade grabbing armsdown lookdown:
                truecenter
                easein 0.2 zoom 1.0
            s "..."
            s -lookdown "You could have attacked me."
            if fighter > 0:
                "I clenched my jaw."
                if fighter > 2 and not fighter_surprise:
                    $ fighter_surprise = True
                    call mercurial_checker from _call_mercurial_checker_16
                    $ fighter_surprise_positive = False
                    $ fighter = 0
                    s "I'm a little surprised."
                    s grabbing armsdown question "What happened to your teeth and claws, hm?"
                    s -question chill "You lost your will and couldn't fight back..."
                else:
                    $ fighter = 0
                    s grabbing armsdown question "But you didn't."
            else:
                p "I- I... but I wasn't going to! I swear!"
                s grabbing armsdown chill "No... You really weren't."
            s grabbing armsdown laugh "Not even when I used the drill! Haha!"
            s grabbing armsdown sadistic "You had a knife... but you were too scared to use it."
            $ stat_love += 10
            s -sadistic "How interesting!"
            if not sex:
                jump day2findknife2
        else:
            s grabbing armsdown lookdown "Hrn..."
            play music suspensestrade fadein 0.5
            "He stopped for a moment, and withdrew a pocket knife."
            show strade grabbing armsdown chill
            "I immediately squirmed under him, expecting more violence." with hpunchtiny
            show strade grabbing chill:
                truecenter
                easein 0.2 zoom 1.05
            play sound "audio/sfx_cut.ogg"
            "But he simply reached behind me and sliced the tape holding my wrists together."
            show strade grabbing armsdown:
                truecenter
                easein 0.2 zoom 1.0
        show strade grabbing sadistic:
            truecenter
            easein 0.2 zoom 1.05
        pause 0.2
        show black with vpunch
        hide strade
        play sound "audio/sfx_impact_thud.ogg" volume 0.5
        "Suddenly, he grabbed my shoulders and shoved me to the floor."
        show basement:
            yalign 1.0
        show black:
            linear 0.5 alpha 0.0
        "I hissed in pain as the nails still lodged in my flesh were squeezed."
        hide black
        show basement:
            yalign 1.0
            easein_expo 0.1 zoom 1.1
        "His hand pushed my face into the concrete."
        if knife:
            s relaxed "Getting loose and finding a knife when you're all alone..."
            s interested "But you can't use it when I'm here?"
            "I could feel his chuckle through his hand." with vpunchtiny
        play music torture3 fadeout 0.2 fadein 0.2
        "In the next moment, he was pulling my underwear down."
        "His intentions became crystal clear as his fingers slipped between my legs from behind."
        "He teased at my entrance, keeping me pinned to the floor."
        "I wanted to squirm away, but the pain of moving was too much."
        "I could only push my arm and knee out to the side."
        "It kept the nails and screw from scraping the floor, but it left me totally defenceless."
        "I heard a zipper open. He took my spreading legs as an invitation."
        "My brutalized body and mind didn't have the strength to resist him."
        "He positioned himself and forced himself inside ruthlessly." with vpunchtiny
        "My hoarse voice could hardly express the agony of this new violation."
        "His own voice, however, had no trouble letting out a shameless moan above me."
        "I tried to stay as motionless as possible to prevent further abuse of my wounds."
        "But it seemed impossible- he wasted no time working into a pounding rhythm." with vpunchtiny
        "My body refused to adapt to his thickness; every motion was more than I could take."
        "His weight was crushing and his breath was hot on my neck."
        show black:
            alpha 0.0
            linear 5.0 alpha 0.8
        "The familiar sense of distance started to pull me under again."
        "My body began to relax as my subconscious resistance broke down."
        "I laid against the concrete as he used my body."
        s loving "Come on..."
        s sadistic "Don't pass out yet..."
        hide black
        "A hand grabbed my punctured arm and squeezed, wrenching another scream from me." with vpunchtiny
        "I could feel the direct effect on his arousal inside me."
        "Another dizzyingly brutal thrust tore me apart." with vpunchtiny
        "His panting and groaning gained intensity with his movements."
        camera:
            linear 0.5 blur 30
            linear 2.0 blur 0
        "Even with every fresh wave of pain, I began to lose grip on my consciousness again."
        "Just as I started to slip under, his teeth sank into my neck." with vpunchtiny
        "He bit down and slammed inside of me, but I didn't have the strength to cry out anymore." with vpunch
        camera:
            linear 0.5 blur 50
            linear 5.0 blur 0
        "I started to lose focus, but I could still feel his cock throbbing, pumping his cum inside."
        "I stayed limp on the floor as he eventually rose off my back."
        "I vaguely heard him cleaning up and calming down."
        show basement:
            yalign 1.0
            linear 0.2 zoom 1.0
            easein_bounce 0.5 yalign 0.4
        $ bound = True
        play music suspensestrade fadeout 0.2 fadein 0.2
        play sound "audio/sfx_tape.ogg" volume 0.5
        "Eventually, he dragged my lifeless body back to the pole and taped my wrists back together."
        show strade grabbing armsdown chill with quickdissolve
        "He snapped his fingers in front of me-"
        show strade grabbing armsdown bored
        "Then sighed at my lack of responsiveness."
    else:
        if knife:
            jump day2findknife
            label day2findknife2:
            play music torture3 fadeout 0.2 fadein 0.2
            s grabbing armsdown sadistic "Do you think I should... punish you, for trying to kill me?"
            show strade grabbing armsdown sadistic:
                truecenter
                easein 0.1 zoom 1.05
            show basement:
                yalign 0.4
                easein 0.5 zoom 0.9
            "He pressed the knife up under my chin."
            "I immediately started shaking."
            p "I... please..."
            show strade grabbing armsdown laugh:
                truecenter
                easein 0.1 zoom 1.0
            show basement:
                yalign 0.4
                easein 0.1 zoom 1.0
            play music suspensestrade fadeout 0.2 fadein 0.2
            "Suddenly he pulled the knife back and laughed."
            s -laugh chill "I won't."
            hide strade with quickdissolve
            show basement:
                easein 0.2 yalign 0.5
            pause 0.2
            if meme:
                show strade turnedaround meme with quickdissolve
            else:
                show strade turnedaround with quickdissolve
            "I watched, bewildered, as he stood and opened a drawer behind him."
            hide strade with quickdissolve
            "He returned with a roll of duct tape and stood behind me."
            "Of course."
            $ bound = True
            play sound "audio/sfx_tape.ogg"
            "He taped my wrists back together, tightly." with hpunchtiny
            show basement:
                easein 0.2 yalign 0.4
            pause 0.2
            show strade grabbing armsdown chill with quickdissolve
            s "I can't blame you for trying."
            s -chill sadistic "That screw should keep you down, anyway!"
            show strade grabbing armsdown lookdown
            "He laughed and admired his work."
        else:
            "I shivered involuntarily as his fingers slid over me."
            "They passed over my wounds and undamaged skin the same way."
            "Despite the pain, I was too weak to make any more sound."

    s grabbing armsdown chill "Maybe that was a little too much..."
    s grabbing armsdown warm "But you were so..."
    "He made a strange sound, like he was holding back some animal noise instead."
    s "{nw}"
    $ stat_love += 10
    show strade grabbing armsdown horny:
        truecenter
        easein 0.1 zoom 1.05
    s "You were {i}perfect{/i}."
    "He gripped the head of a nail lodged in my arm."
    s "The way you scream makes me- ahh..."
    s -horny "It makes me feel crazy."
    if strade_love >= 100:
        jump lovedeath
    $ stat_health -= 1
    show strade grabbing armsdown sadistic:
        truecenter
        easein 0.1 zoom 1
    play sound "audio/sfx_gore_wet.ogg" volume 0.5
    "I winced as he yanked the nail out and tossed it aside." with vpunchtiny
    "It was nowhere near the pain I just endured, but I was already well past my limit."
    "His finger closed around the second nail."
    s -sadistic warm "I'm glad you couldn't choose."
    $ stat_health -= 1
    "He pulled the other nail out, just as quickly." with vpunchtiny
    s -warm "This was more fun, anyway."
    hide strade with quickdissolve
    show strade close2 concentrating:
        yalign 0.0
    with quickdissolve
    "He finally backed off and hovered over the screw."
    "I could imagine what was coming, so I tensed up with the tiny shred of energy I had left."
    "He wedged his fingers between the head of the screw and the bloody skin underneath."
    $ stat_health -= 1
    $ stat_sanity -= 2
    show strade close2 lookdown
    play sound "audio/sfx_gore_wet.ogg"
    "Then wrenched it out with a grunt." with vpunchtiny
    "It was like a lightning strike through my leg, but I couldn't seem to scream anymore."
    show strade close2 relaxed
    "He sighed with contentment."
    if sanity <= 0 or health <= 0:
        jump healthsanitydeath
    s -relaxed chill "You really are something special."
    "I felt like a discarded heap of torn up nerve endings and meat."
    s -chill interested "Ah! I almost forgot to clean you up!"
    s -interested thinking "Hmm."
    hide strade with quickdissolve
    show basement:
        easein 0.5 yalign 0.6
    "He walked away, doing something with the cabinets I couldn't be bothered to watch."
    show strade close2 chill with quickdissolve
    show basement:
        easein 0.2 yalign 0.4
    show strade close2 chill:
        easein 0.2 yalign 0.0
    "Eventually, he returned with the medical pack I saw last time."
    s close2 chillsmirk "You won't need any stitches this time."
    s close2 interested "All your holes are tiny!"
    show strade close2 laugh
    "He laughed lightly, but I couldn't see what was funny."
    show strade close2 lookdown
    "He took his time with a warm, wet cloth, cleaning my bleeding wounds."
    "The pressure just aggravated the injuries, but something about the cloth was slightly relaxing."
    show strade close2 concentrating:
        easein 3.0 yalign 1.0
    show basement:
        easein 3.0 yalign 0.6
    "Then, he wrapped the holes in clean, white bandages."
    "I wondered for a moment why he even bothers."
    camera:
        linear 0.5 blur 30
        linear 3.0 blur 0
    "I'm going to die down here anyway."
    show basement:
        easein 0.2 yalign 0.4
    show strade close2:
        easein 0.2 yalign 0.0
    s "There!"
    s close2 chillsmirk "I don't want you to have infections, I want you to be fresh and awake for me!"
    "My heart pounded for a moment as I frantically wondered if he could read my mind."
    s close2 warm "I'll let you rest~"
    show strade close2 warm:
        easein 0.2 yalign 1.0
    show basement:
        easein 0.2 yalign 0.6
    pause 0.2
    show black with eyedissolve_close
    stop music fadeout 0.5
    "I let out an involuntary sigh and closed my eyes."
    hide strade

    if liebchen:
        s loving "Good night, mein liebchen."
    else:
        s loving "Good night, buddy."
    play sound "audio/sfx_door_close.ogg"
    "I heard him walk up the stairs and close the door."
    "I was finally alone..."
    scene basement dark:
        yalign 0.8
        easein 0.5 yalign 0.5
    with eyedissolve_open
    "I groaned and forced myself to stay awake."
    $ knife = False
    jump night2

label knifeattackfailure:
    "I watched him while moving my wrists carefully."
    "I concentrated on moving as little as possible as I slipped one hand from the tape."
    show strade close2 chillsmirk with quickdissolve
    s "You're staring~"
    "I gulped as my thoughts raced."
    p "It... uh... it hurts..."
    "My fingers crept towards the hilt of the knife."
    s -chillsmirk interested "Oh?"
    "My hand closed around the handle."
    show strade close2 chillsmirk:
        xalign 0.5
        easein 0.2 zoom 1.05


    s "{size=10}{i}Wat mutt, dat mutt.{/i}{/size}"
    "He leaned in, closer."
    "Now!"
    label knifeattackfailure2:
    stop music fadeout 0.2
    stop ambient fadeout 0.2
    scene black
    play sound "audio/sfx_knife_swing.ogg"
    show attack_slash onlayer transient
    "My muscles tensed, and I sprang, slashing at him."
    "In one moment, silence became a scream, stillness became motion."
    scene basement:
        yalign 1.0
    play ambient basement fadein 0.2
    play music torture2 fadein 0.5
    play sound "audio/sfx_impact_thud.ogg"
    "And I was thrown to the floor." with vpunch
    "He'd jerked back just before the knife could reach him, then slammed me to the ground by my arm."
    "His weight crushed me as I slowly processed my failure."
    s shocked "A knife!"
    "His knee moved to my back and pushed the air out of my lungs."
    s worried "And where did you get that?"
    if meme:
        p "You leave weapons all over the place, dude."
        p "It's almost like you want to be attacked."
        "He yanked my knife from me."
        s unhinged "Haha... You got me."
        p "Seriously!?"
        s knowing "We're not that different."
        s sadistic "Unfortunately, you {i}did{/i} lose."
        p "Huh?"
    else:
        "He pulled the knife out of my grip as I refused to answer."
        s sad "... It doesn't matter."
        "His tone sounded flat and resigned."
        "It sent a cold shiver through me."
        s "I have to..."
        "{nw}"
    show strade chinknife with dissolve
    "His fist thumped down to the floor in front of my face, gripping the hilt of the knife."
    show strade chinknife:
        easein_bounce 0.2 yalign 0.0
    "He sighed dejectedly as his other hand gripped me painfully by the neck and pulled me forward."
    "Up... and over the blade of the knife."
    p "No! WAIT!"
    show strade chinknife:
        yalign 0
        xalign 0.5
        easein 0.5 zoom 1.05
    "His hand moved to the back of my head and started pushing it down."
    p "I'M SORRY! WAI-"
    $ stat_sanity -= 10
    $ stat_health -= 5
    show strade chinknife:
        yalign 0
        xalign 0.5
        easein 1.0 zoom 1.1
    "The point of the knife pushed into the bottom of my chin."
    "I screamed and tried to push back in vain."
    "It easily drove through the soft flesh beneath my jaw."
    $ stat_sanity -= 10
    $ stat_health -= 10
    show strade chinknife:
        yalign 0
        xalign 0.5
        easein_bounce 0.5 zoom 1.2
    "My head was being forced down, and the blade slowly pushed up through my tongue, into my mouth."
    play sound "audio/sfx_knife_stab.ogg"
    $ stat_sanity -= 100
    $ stat_health -= 100
    show strade chinknife:
        yalign 0
        xalign 0.5
        easein 2.0 zoom 1.5
    show effect_bloodsplatter_thick onlayer transient
    show red:
        alpha 0.0
        linear 3.0 alpha 1.0
    "My scream became a gurgle as my mouth filled with blood."
    "And still, the knife drove up higher..."
    "Until-"
    stop music fadeout 0.2
    stop ambient fadeout 0.2
    $ deathmessage = "Your plan went to your head"
    $ persistent.endings.add("Your plan went to your head")
    $ persistent.deathcounter += 1
    $ persistent.deathtokens += 1
    $ renpy.save_persistent()
    jump death

label knifeattacksuccess:
    "I watched him while moving my wrists carefully."
    "I concentrated on moving as little as possible as I slipped one hand from the tape."
    show strade grabbing armsdown question at center
    s grabbing armsdown question "Squirming~?"
    show strade grabbing armsdown horny
    "I gulped as my thoughts raced."
    "I moved my body against his, playing into his assumption."
    "As my fingers crept towards the hilt of the knife."
    "I could feel his breath."
    "Part of me didn't want to do it."
    "My will to survive had to stomp down my growing feelings of..."
    "I mentally shook myself."
    "My hand closed around the handle."
    stop music
    stop ambient
    play sound "audio/sfx_knife_stab.ogg"
    show strade stabbed1
    show black behind strade
    if meme:
        $ renpy.notify(player_name + "'s one-handed skill increased by 1!")
    "Now!!!" with vpunch
    "Everything seemed to slow down for a moment."
    show strade stabbed2
    "There was no scream- only silence between us as my fingers slid away from the hilt."
    s "A-"
    play music torture2 fadein 2.0
    window hide
    pause 0.5
    show strade stabbed3
    pause 1
    show strade stabbed4
    pause 1
    play sound "audio/sfx_knife_stab.ogg"
    show black zorder 2 with quickdissolve
    show effect_bloodsplatter_thick onlayer transient with vpunchtiny
    pause 1
    show strade stabbed5
    hide red
    show red behind strade
    hide black
    show strade stabbed5:
        truecenter
        easein 0.1 zoom 1.05
    if achievement.has("ach_neck") != True:
        $ persistent.ach_neck = True
        $ achievement.grant("ach_neck")
        $ renpy.notify("{image=diamond} Achievement Unlocked: NECK")
        init:
            $ achievement.register("ach_neck")
            $ achievement.sync()
            $ renpy.save_persistent()
            if persistent.ach_neck == True and achievement.has("ach_neck") != True:
                $ achievement.grant("ach_neck")
                $ achievement.register("ach_neck")
                $ achievement.sync()
    s "You got me!"
    "His voice had a gurgling croak to it."
    s "Now it's my turn!"
    "The reality of the situation crashed over me like icy water."
    scene black
    "I scrambled backwards, my newly freed hands slipping over the basement floor." with vpunchtiny
    $ stat_sanity -= 20
    $ stat_health -= 5
    scene strade stabbing1
    play sound "audio/sfx_impact_bone.ogg" volume 0.25
    "The knife lashed forward and sank into the meat of my leg." with vpunch
    "I screamed as he pulled me back towards him."
    if fighter > 2:
        "I punched, clawed, and thrashed against him."
    else:
        "I tried to fight back as my limbs were frozen in fear."
    "But his assault was as solid as a machine." with vpunchtiny
    show strade stabbing1:
        truecenter
        easein_expo 0.2 zoom 1.5
    pause 0.2
    show black
    pause 0.2
    $ stat_sanity -= 20
    $ stat_health -= 50
    scene basement:
        yalign 0.0
    show strade stabbing2
    play sound "audio/sfx_knife_stab.ogg"
    "He slammed the blade of the knife into my chest." with vpunch
    "The force knocked the wind from me."
    show strade stabbing3 with quickdissolve
    "I laid motionless under him as he pulled the knife out of my chest."
    "His own blood poured from his wound and onto me."
    s "I... like you so much."
    s "Want to play with you... forever."
    show strade stabbing4 with quickdissolve
    "He coughed and raised the bloody point to my face."
    "His other hand clamped over my face, smearing both of our blood."
    if lover > 5:
        "What have I done?"
        "I wanted to be with him too..."
    else:
        "I couldn't scream."
        "I couldn't shake him off."
    show strade stabbing4:
        truecenter
        easein 0.5 zoom 1.05
    "The tip approached my eye, shaking."
    $ stat_sanity -= 20
    $ stat_health -= 5
    show strade stabbing4:
        truecenter
        easein 0.5 zoom 1.1
    show red:
        alpha 0
        linear 0.5 alpha 1.0
    play sound "audio/sfx_gore_wet.ogg"
    "And sank right in."
    "My body arched and my mouth opened wide for a scream that couldn't form."
    $ stat_sanity -= 5
    $ stat_health -= 5
    "The metal edge scraped my eye socket and messily carved out the pulpy mess that used to be my eye."
    "Was he laughing or coughing?"
    play sound "audio/sfx_knife_drop.ogg" volume 0.25
    "First I heard the knife clatter to the ground."
    play sound "audio/sfx_clothing.ogg" volume 0.5
    "Then his weight collapsed onto me." with vpunch
    stop ambient fadeout 3.0
    stop music fadeout 3.0
    "I couldn't breathe."
    "A wet hand slid across the mess on the floor to cup my face."
    if lover > 5:
        "Were our hearts slowing down together?"
        "I raised a shaking arm to touch his hand."
    "I could feel his face against my other cheek, moving."
    if meme:
        p "It's gonna be really funny..."
        p "When Ren finds us."
        hide strade
        s empty "Heh!"
    else:
        "Trying to talk."
        "But nothing ever came out."
    $ deathmessage = "An eye for an eye"
    $ persistent.endings.add("An eye for an eye")
    $ persistent.deathcounter += 1
    $ persistent.deathtokens += 1
    $ renpy.save_persistent()
    jump death

label night2:
    $ save_name = "Night Two - " + player_name
    "I have to do something..."
    "I have to find some way out of here."
    "I won't last much longer."
    "My body wouldn't answer the desperation of my mind."
    show basement dark:
        easein_bounce 0.5 yalign 0.8
    "I couldn't even seem to keep my head up."
    "I sighed and surrendered to sleep."
    stop ambient fadeout 0.5
    scene black with eyedissolve_close
    show pitchblack onlayer screens zorder 200 with quickdissolve
    pause 2.0
    hide pitchblack onlayer screens with quickdissolve
    play ambient basement fadein 0.5
    if renreturn or rennoncon:
        if meme:
            play sound "audio/sfx_meme_sniff.ogg"
            pause 2.0
        play sound "audio/sfx_harp_sting.ogg"
        $ persistent.rendiscovered = True
        scene basement dark:
            truecenter
            zoom 0.9
        camera:
            blur 30
        show ren nosy:
            truecenter
            zoom 1.2
        with eyedissolve_open
        pause 0.5
        camera:
            linear 0.2 blur 0
        show basement dark:
            truecenter
            easein 0.2 zoom 1.0
        show ren nosy:
            truecenter
            easein 0.2 zoom 1.0
        p "!!!"
        show basement dark:
            zoom 1.0
        "I froze, not understanding what I was seeing for a moment."
        "The figure in front of me was definitely not {i}him{/i}."
        hide ren with quickdissolve
        show basement dark:
            easein 0.2 yalign 0.55
        pause 0.2
        show ren with quickdissolve
        play music ren fadein 0.2
        r "I couldn't sleep."
        "I pulled my aching legs towards myself."
        "Those ears... and tail."
        "Am I dreaming?"
        r lookaway "I'm not gonna hurt you."
        r staring "I just wanted to... take a look at you."
        "I couldn't seem to find my voice."
        "I could only stare at him."
        "After I got over most of the initial shock, I realized that he was staring at me too."
        "I thought I was used to wearing nothing but my underwear, but..."
        "I shifted my legs to try and hide my body a little."
        r surpriselookaway "Oh! Uh..."
        hide screen bar_sanity
        hide screen bar_HP
        menu:
            "\"Who are you?\"":
                $ ren_love += 1
                $ ren_name = "Ren"
                r -lookaway "Ren."
                p "Oh... I'm-"
                if player_name.lower() == "ren":
                    r lookaway "[player_name]."
                    r "I know."
                    r lookdown "I guess he's starting a {i}collection{/i}."
                    show ren relaxed
                    "He sighed."
                elif player_name.lower() == "strade":
                    r staring "[player_name]."
                    r "I know."
                    r lookaway "I can't believe I have to deal with two of you now."
                    show ren relaxed
                    "He sighed."
                elif player_name.lower() == "lawrence":
                    r staring "[player_name]..."
                    p "Is there something wrong with that?"
                    r lookaway "No. It just gives me a weird feeling."
                    show ren relaxed
                    "He sighed."
                else:
                    r lookaway "[player_name]. I know."
                r -lookaway "He talks about you a lot."
            "\"What are you?\"":
                $ ren_love -= 3
                r surprised "..."
                if meme:
                    r smile "I'm an alpha."
                    p "... What?"
                    r staring "Are you an omega?"
                    p "Hey, what the fuck are you talking about."
                    r "I bet you are. I can smell it."
                    show ren lookaway
                else:
                    r annoyed "I'm beastkin."
                    r "And yes, the ears and tail are real."
                    r lookaway "You really have more important shit to be worried about."
                    "I watched his ears and tail move in the darkness."
                    "I must be dreaming."
                $ ren_name = "Ren"
                r "My {i}name{/i} is Ren."
                if meme:
                    p "No, hold on, what about the omega thi-"
                    "He quickly cut me off."
                else:
                    "I opened my mouth to reply, but he quickly cut me off."
                r -lookaway "And you're [player_name]. I know."
                r lookaway "He talks about you."
            "\"Are you real?\"" if sanity < 30:
                if meme:
                    r squint "No."
                    hide ren with Dissolve(1.0)
                    p "Wh-"
                    show basement dark:
                        easein 0.25 xalign 0.0
                        pause 0.5
                        easeout 0.25 xalign 0.5
                        easein 0.25 xalign 1.0
                        pause 0.5
                        easeout 1.0 xalign 0.5
                    p "What the fuck..?"
                    show ren smile with quickdissolve
                    r "Just kidding."
                    show ren lookaway
                else:
                    show ren surprised
                    "I kept blinking, as if he might disappear."
                    r "Are you okay?"
                    p "I... Uh..."
                    r -surprised "I guess he really messed you up already..."
                    r lookaway "I'm real."
                $ ren_name = "Ren"
                r "My name is Ren."
                r "Just-"
                r relaxed "Try to relax if you can."
                r "If you go crazy, he'll finish you off."
                r sad "He always does."
            "???" if sanity >= 30:
                pass
        "\"He\"."
        show ren -lookaway
        "Strade appeared in my mind like a lightning strike."
        "I knew then, without a doubt, I was awake."
        "A thousand questions exploded in my head."
        "One rose to the top and fell out of my mouth before I could organize them."
        show ren surprised
        p "Will you help me?"
        r lookaway "... I can't."
        r defensive "Look, it's not that I don't want to, okay?" with quickdissolve
        r "I want you to last a long time!"
        r "As long as you're alive, he'll leave me-"
        r lookaway "..." with quickdissolve
        r -lookaway "But he doesn't know I'm here. I'm not supposed to be down here."
        hide screen bar_sanity
        hide screen bar_HP
        menu:
            "\"So you're not... 'with' him?\"":
                show ren surprised
                r "\"With!?\""
                show ren incredulous
                r "..."
                show ren relaxed
                "He sighed for a moment before answering me."
                r lookaway "No. I am not 'with' him."
            "\"Are you... like me, then?\"":
                $ ren_love += 1
                show ren relaxed
                "He sighed."
                r lookaway "Yeah. I guess you could say that."
            "\"What happens if he finds out you're down here?\"":
                $ ren_love -= 1
                r angry "That better not be a threat."
                r "Cuz, you know, he'd fuck us both up."
                "I gulped."
                show ren lookaway
                "Something in his tone made it clear that he was not exaggerating in the slightest."
            "???" if fighter <= 1:
                pass
            "\"There's two of us! We could take him!\"" if fighter > 1:
                r lookdown "... You must be joking."
                "I followed his gaze and looked at my legs."
                r lookaway "I'm not trying to be mean."
                r "But you don't look like you can even walk."
                r "And I can't do anything either."
        r collar "Do you see this collar?"
        r -lookaway "It's a shock collar."
        r lookaway "And he always has a remote for it."
        r "If I do anything wrong, or if I step outside the house-"
        r sad "It'll electrocute me."
        "I took a moment to process the onslaught of new information."
        show ren relaxed
        p "So... you can't do anything."
        r lookaway "Now you're getting it."
        hide screen bar_sanity
        hide screen bar_HP
        menu:
            "\"But then... why? Why even come down here?\"":
                p "If you know you can't help me, and it's this big risk..."
                show ren surprised
                p "Why?"
                r lookaway "..."
                r sad "It's been months."
                r "Since I've been able to talk to anyone else."
            "\"How did you end up like this?\"":
                $ ren_love += 1
                show ren -lookaway
                p "Like... here."
                r lookaway "I uh..."
                r defeated "Probably a lot like you."
                r "I was at a bar and... He took me home."
                r "He tied me to that pole, and..."
                r sad "Uh..."
                show ren surprised
                p "It's okay. You don't need to say."
                show ren relaxed
                p "I know what he does."
                r rueful "Heh... right."
                r shrugging "Well, I guess he liked me."
                r defeated "Maybe it's my stupid ears or whatever."
                r "But one day he said he didn't want to kill me anymore."
                r "And then he put this collar on me."
                r rueful "And... here I am."
            "\"Aren't you scared that he'll kill you?\"":
                r defeated "I'm always scared that he'll kill me."
                r @ shrugging "He loses control all the time."
                r "But... I don't know."
                r "I just wanted to talk to someone else for once."
            "\"Why does he... do this?\"":
                if ren_love >= 2:
                    r lookdown "I... I don't really know."
                    r lookaway "He's told me a lot of stuff."
                    r shrugging "Some of it makes sense, some of it doesn't."
                    r lookdown "He says he can feel what other people are feeling."
                    r sad "-That when it's extreme, it's... exciting."
                    r "I don't think he's lying about that either."
                    r defeated "... He usually tells the truth."
                else:
                    r annoyed "How the hell should I know!?"
                    r defeated "..."
        show ren defeated
        p "I... see."
        "I tried to calm the storm in my head."
        "I don't think he's dangerous... but I don't think he can save me either."
        if ren_love >= 2:
            $ rengrate = True
            r relaxed "Look... I can't help you-"
            r lookaway "Much."
            r "But..."
            show ren drain1 with quickdissolve
            show bar_stomp_1 at bar_drain_1_transform
            show bar_stomp_2 at bar_drain_2_transform
            "He suddenly crouched down to the floor."
            r "Sometimes he takes me back down here."
            r "And... leaves me."
            r "So I hid these."
            show ren drain2 with quickdissolve
            play sound "audio/sfx_grate_open.ogg"
            "He lifted up the grate on the drain in the middle of the floor."
            "Then he withdrew a tiny pill bottle."
            r "Pain killers."
            hide bar_stomp_1
            hide bar_stomp_2
            pause 0.1
            hide ren
            show basement dark:
                transform_anchor True
                yanchor 0.5
                xanchor 0.5
                yalign 0.5
                rotate 0
                easein 0.5 yalign 0.2 rotate 10
            with quickdissolve
            pause 0.5
            show ren pill with quickdissolve
            pause 0.6
            show screen knifeattack(result="ren",placement="side")
            "He approached me with a pill on his finger, then he lifted it to my mouth."
            "I couldn't help but notice the large curved claw on his fingertip."
            "What if he's lying?"
            hide screen knifeattack
            "I shook my head internally. None of that matters."
            if meme:
                p "Could you wrap it in a piece of cheese or something?"
                r "Just eat the random pill."
                p "... Fine."
            $ painkiller += 1
            show ren pill:
                truecenter
                easein 0.5 zoom 1.2
            show basement dark:
                yalign 0.2
                easein 0.5 zoom 1.05
            "I leaned forward, and he pushed the pill between my lips."
            if ren_love > 2:
                "His touch lingered for a split second longer than I expected."
                "Or had I imagined that?"
            "It was difficult to swallow with my dry mouth, but I eventually managed."
            hide ren with quickdissolve
            show basement dark:
                easein 0.5 yalign 0.55 rotate 0 zoom 1.0
            play sound "audio/sfx_grate_close.ogg"
            "He put the bottle and grate back."
            show ren lookaway with quickdissolve
            r "If you're alone you can get it with your feet."
            r shrugging "It's not easy, but... it's not like you'll have anything else to do."
            r lookaway "And one last thing."
            r "The night footage gets deleted automatically after a couple of days."
            r "He won't find out if you don't give him a reason to check."
            r angry "So DON'T give him a reason to check."
            if meme:
                show ren surprised
                p "Wait, Ren!"
                p "Thanks for showing me your fox hole."
                r squint "Don't call it that."
        r lookaway "Anyway..."
        r -lookaway "I have to go."
        r defeated "I've pushed this too far already."
        hide screen bar_sanity
        hide screen bar_HP
        menu:
            "\"Thank you, Ren.\"":
                $ ren_love += 1
                r rueful "..."
                r "Stay alive, [player_name]."
                r defeated "As long as you can."
            "\"Please don't leave me here!\"":
                r "..."
                if ren_love > 1:
                    r @ sad "I'm sorry."
                else:
                    r @ lookaway "I'm sorry."
            "\"Wait! Can't you untie me?\"" if bound:
                if ren_love >= 3:
                    r surprised "I..."
                    r relaxed "Fine."
                    show ren relaxed at leaveright
                    hide ren
                    "My heart leapt in my chest."
                    "I felt him wedge his fingers in the duct tape."
                    play sound "audio/sfx_cut.ogg"
                    "Then he flexed, tearing through the tape with his claws."
                    "My wrists hurt from the pressure for a second."
                    $ bound = False
                    "But then they were free."
                    show ren at enterleft
                    "I rubbed my wrists and looked up at him."
                    show ren surprised
                    p "Thank you... thank you!"
                    r angry "You did that yourself, okay?"
                    show ren
                    p "I won't breathe a word about it."
                    r lookaway "... Good."
                else:
                    r surprised "I..."
                    r lookaway "I'm sorry."
            "\"Will you be okay?\"" if crier > 3:
                $ ren_love += 2
                r surprised "Me?"
                r rueful "You're the one tied to the pole."
                r lookaway "Don't worry about me."
                r "I've been here for months. I know how to survive."
                r rueful "Just worry about yourself."
                if fighter > 0:
                    p "I'm gonna get us both out of here."
                else:
                    p "I..."
                    p "I'll find some way to get us out of here."
                r shrugging "Heh. Good luck with that."
                r lookaway "Anyway..."
            "???" if crier <= 3:
                pass
            "Nod at him":
                pass
        r defeated "I really have to go now."
        show ren defeated at leaveleft
        hide ren
        stop music fadeout 0.5
        pause 0.2
        show basement dark:
            easein 0.5 yalign 0.2 xalign 0.2
        "He turned and left, moving deftly to the stairs."
        if rennoncon:
            play sound "audio/sfx_door_open.ogg"
            "The door to the basement opened a moment too soon."
            show basement dark:
                easein 0.2 yalign 0.5 xalign 0.5
            pause 0.2
            show ren backingaway:
                yalign 1.0
                yoffset 60
                alpha 0
                xcenter 0.6
                easein 0.2 yoffset 70 xcenter 0.8 alpha 1.0
            pause 0.2
            hide basement
            show basement dark behind ren:
                yalign 0.5 xalign 0.5
            play music suspensenight fadein 0.5
            "Ren backed away as heavy footsteps creaked down the stairs."
            show strade night2 at enterleft:
                xcenter 0.4
            s "I had a feeling you were sneaking down here!"
            show ren left with quickdissolve
            "Ren's demeanor changed entirely."
            r @ left sorry "Strade... I- I'm sorry, I-"
            hide screen bar_HP
            hide screen bar_sanity
            menu:
                "Defend Ren":
                    $ ren_love += 2
                    show strade night2 surprised
                    show ren left surprised
                    p "It was my fault!"
                    show strade night2 interested
                    "Strade turned his attention to me."
                    p "I was making noise... and he was just making sure I was still tied up."
                    s night2 surprised "Really?"
                    show ren left
                    s night2 rensmirk "I didn't know you were so eager to help, Ren!"
                "Defend yourself":
                    $ ren_love -= 3
                    $ fighter += 1
                    show strade night2 surprised
                    show ren left surprised
                    p "I was just sleeping, I didn't do anything!"
                    p "He came down here... and tried messing with me!"
                    show ren left angry
                    show strade night2 rensmirk
                    r "..."
                    s night2 interested "Is that so?"
                    show ren left sorry
                    s night2 renlove "That doesn't sound much like Ren."
                    s night2 "Were you messing with [player_name]?"
                    r left angry "No! Of course I wasn't... [player_name] is lying!"
                    if fighter >= 2 or fighter_surprise:
                        show ren left
                        s night2 laugh "Haha!"
                        s night2 interested "Interesting..."
                    else:
                        $ fighter_surprise = True
                        call mercurial_checker from _call_mercurial_checker_17
                        $ fighter_surprise_ren = True
                        $ fighter = 1
                        show ren left
                        s night2 surprised "Really?"
                        show ren left surprised
                        s night2 interested "You haven't been much of a fighter so far."
                        s "But now that fresh meat is on the table, you've become a butcher eh?"
                        show ren left frustrated
                        s night2 renlove "Throwing poor Ren into traffic..."
                        s night2 interested "I'm a little surprised at you."
                    show ren left frustrated
                    s night2 rensmirk "I bet that makes you pretty angry, eh, Ren?"
                "Stay out of it":
                    "I kept my head down, trying to avoid attracting Strade's attention."
                    s "It's okay, I understand!"
                    s night2 renlove "[player_name] is so cute, I don't want to stay away either."
                    s night2 rensmirk "Right?"
                    r left sorry "I... guess."
                    s night2 renlove "And it might be my fault too..."
                    show ren left surprised2
                    s night2 "I've been neglecting you!"
                    r "No, that's-"
                    show ren left frustrated
                    s night2 rensmirk "I have! And I know how... frustrated you can get."
            show ren left
            s night2 "Oh!"
            s night2 renlove "I have an idea."
            show ren left surprised2
            s night2 rensmirk "Why don't {i}you{/i} have a go with [player_name]?"
            if ren_love > -2:
                show strade night2
                r left sorry "What!? No! I... can't."
                show ren left surprised2:
                    easein 0.2 xoffset 15
                play music torturenight1 fadeout 0.2 fadein 0.2
                s night2 remote1 "No?"
                show ren backingaway:
                    easein 0.2 xoffset 20 yoffset 80
                r "Wait!"
                play ambient "<from 0 to 2>audio/ambient_battery.ogg" volume 1.5
                queue ambient basement
                show strade night2 remote2
                show ren left shocked at spriteshake:
                    xcenter 0.83
                    ycenter 0.52
                pause 2.0
                show strade night2 rensmirk
                show ren left hurt:
                    xcenter 0.83
                    ycenter 0.5
                    yoffset 90
                    easein 0.2 yoffset 70
                r "..."
            else:
                r left cold "..."
            if ren_love >= 3:
                r "I..."
                show strade night2 interested
                r left hurt2 "... Sorry."
            else:
                show strade night2 interested
                r left cold2 "... Fine."
            hide strade with quickdissolve
            play sound "audio/sfx_rummage.ogg"
            "Strade opened a drawer and retrieved a handful of zip ties."
            show screen knifeattack(result="noncon",placement="side")
            show ren left avoid with quickdissolve
            show basement dark:
                easein 0.2 xalign 0.7 yalign 0.5
            show ren left avoid:
                easein 0.2 xalign 0.5
            "Then he moved behind me and approached my wrists on the pole."
            s night "Let's get you off of there."
            p "You can't be serious!?"
            p "Ren!?"
            "I pleaded desperately, but he wouldn't look me in the eye."
            hide screen knifeattack
            if bound:
                play sound "audio/sfx_cut.ogg"
                "Strade cut through the tape holding my wrists together." with hpunchtiny
            else:
                if takeknife:
                    "Strade reached around me and found the loose tape."
                    s night surprise "Wha-"
                    s "Again!?"
                    s night concentrate "Are you some kind of Houdini? I just taped you back up!"
                    pause 0.5
                else:
                    "Strade removed the loose tape around my wrists." with hpunchtiny
                    "He clicked his tongue and I started to sweat."
                    s night question "This tape was barely on there..."
                    pause 0.5
                show ren left surprised
                s @ night accuse "Ren?"
                r left afraid "I didn't do anything!"
                r "I just got down here..."
                s night question "Mmhm."
            show basement dark:
                ypos 0
                yalign 0.5
                linear 0.1 xalign 0.5 ypos 500
                easein 0.1 ypos 1050
            show ren left afraid:
                easein 0.2 ycenter 2.0
            show strade night2 noncon:
                ycenter -1.0
                easein 0.2 ycenter 0.4
            pause 0.2
            play sound "audio/sfx_clothing.ogg"
            "Before I could do or say anything, he pulled me by the wrist onto the floor." with vpunch
            play sound "audio/sfx_ziptie.ogg"
            "Then he smashed my wrists together and fastened them with a tie over my head." with vpunchtiny
            if knife:
                s night2 noncon surprised "Oh wow!"
                s "What is {i}that?{/i}"
                $ knife = False
                "{nw}"
                show strade night2 noncon knife with quickdissolve
                "He grabbed the knife that was revealed by my change in position."
                s "How long have you had this?"
                if meme:
                    play sound "audio/sfx_knife_stab.ogg"
                    queue sound "audio/sfx_knife_drop.ogg" volume 0.5
                    show pitchblack
                    pause 0.2
                    show effect_bloodsplatter onlayer transient
                    pause 0.2
                    hide pitchblack
                    $ stat_health -= 1
                    $ stat_health += 1
                    s night2 noncon meme "Ah-" with vpunchtiny
                    p "Augh!"
                    s night2 noncon meme2 "Sorry!"
                    s "I didn't mean to drop it."
                    "{nw}"
                    show strade night2 noncon with quickdissolve
                else:
                    "{nw}"
                    show strade night2 noncon with quickdissolve
                    play sound "audio/sfx_knife_drop.ogg" volume 0.5
                    "He discarded the knife and chuckled down at me."
                s "I'll have to be a lot more careful."
                s "But for now..."
            s night2 noncon lookup "Ren?"
            hide ren
            "Strade gestured to my helpless body on the floor."
            s "Go ahead."
            show basement dark:
                ypos 1050
                easein 0.2 ypos 350
            show strade night2 lookup:
                ycenter 0.4
                easein 0.2 ycenter -2.0
            pause 0.2
            show ren noncon reluctant with quickdissolve
            "Ren sighed and approached me."
            if ren_love >= 3:
                r "I'll... try to be gentle."
            else:
                r "..."
            if sex:
                show basement dark:
                    easein 0.2 ypos 1050
                show strade night2 lookup:
                    ycenter -2.0
                    easein 0.2 ycenter 0.4
                show ren noncon reluctant:
                    easein 0.2 ycenter 2.0
                s "Come on, don't act so shy."
                show strade night2 noncon
                play sound "audio/sfx_clothing_short.ogg"
                "I gasped as Strade knelt down and yanked my underwear off in front of him." with hpunchtiny
                s night2 noncon smirk "I've seen you with the videos~"
                show basement dark:
                    easein 0.2 ypos 350
                show strade night2 lookup:
                    easein 0.2 ycenter -2.0
                show ren noncon reluctant:
                    easein 0.2 ycenter 0.5
                "I expected Ren to argue, protest... anything."
                "But he didn't."
                show ren noncon with quickdissolve
                "He knelt in front of me and pulled down his sweats."
                p "Ren!"
                "He ignored my protest and pushed my mangled legs apart easily."
                if ren_love >= 3:
                    r noncon away "Just relax."
                    r "This is going to happen anyway, so don't bother fighting it."
                else:
                    r noncon away "Just... Shut up."
                "His voice was flat and defeated."
                "I tried to struggle, but Strade held me tight." with hpunch
                show basement dark:
                    easein 0.2 ypos 900
                show ren noncon away:
                    easein 0.2 ycenter 0.8
                pause 0.2
                show ren noncon2:
                    ycenter 0.5
                with quickdissolve
                play music torturenight3 fadeout 0.2 fadein 0.2
                "As Ren mounted me, the reality of the situation became clear."
                "I wasn't going to be allowed to fight back."
                "I felt Ren's body against mine."
                "I stiffened in shock as I noticed- he was completely hard already."
                "Light from the staircase was glinting off his electric collar."
                "He can't stop this any more than I can..."
                "He wasted no time positioning himself, but he did move slowly."
                show ren noncon2 closed
                "He pushed into me, allowing my body some time to adjust to him."
                "But he never stopped."
                "I knew he was trying to make it a little easier for me..."
                "I clenched my jaw and tried not to cry out."
                "Despite his pace, the violation was just as inescapable as Strade."
                "He buried himself fully inside of me and let out a long breath."
                if lover > 3:
                    "I knew Strade was watching too."
                    "My face was hot with embarrassment... or something else I wouldn't admit."
                else:
                    "I tried not to think about Strade watching."
                "We both knew he couldn't stay still."
                "He pulled out halfway and shoved himself back inside." with vpunchtiny
                "My own discomfort seemed to be reflected in his movements."
                "He moved again, shaky and hesitant."
                if ren_love > 0:
                    "Some tiny voice at the back of my head told me to comfort him."
                    "I tried to bring my arms in front of me again, imagining a light touch may be reassuring."
                else:
                    "I started to worry that his slow movements were going to make Strade angry."
                    p "Just-"
                show ren noncon2 pin:
                    truecenter
                    zoom 1
                    easein 0.1 zoom 1.05
                "A clawed hand shot out and pinned my arms back down above my head." with vpunchtiny
                "He pumped inside of me, harder." with vpunchtiny
                "I laid there, paralyzed and shocked into silence."
                "His hesitation seemed to evaporate."
                "His hand stayed on my bandaged arm, and squeezed."
                "I yelped at the unexpected assault, and his hand only tightened."
                p "Ren... my arm, that hurts..."
                "I wanted to believe it was a mistake."
                $ stat_health -= 1
                $ stat_sanity -= 5
                "I was answered with claws and a brutal thrust." with vpunchtiny
                if crier >= 1:
                    "Hot tears pricked the corners of my eyes."
                else:
                    "My stomach felt like a stone."
                if lover > 5:
                    "I bucked and writhed as my body tried to escape the abuse."
                    show ren noncon2 pin look
                    "Then, a sharp groan above me froze all movement."
                    "As soon as Ren stopped moving, I felt the heat behind me."
                    "I'd been squirming into him- rubbing my head into Strade's lap."
                    hide strade
                    if achievement.has("ach_threes_a_crowd") != True:
                        $ persistent.ach_threes_a_crowd = True
                        $ achievement.grant("ach_threes_a_crowd")
                        $ renpy.notify("{image=diamond} Achievement Unlocked: THREE'S A CROWD")
                        init:
                            $ achievement.register("ach_threes_a_crowd")
                            $ achievement.sync()
                            $ renpy.save_persistent()
                            if persistent.ach_threes_a_crowd == True and achievement.has("ach_threes_a_crowd") != True:
                                $ achievement.grant("ach_threes_a_crowd")
                                $ achievement.register("ach_threes_a_crowd")
                                $ achievement.sync()
                    s night horny "I can't stay out of it if you're going to do {i}that{/i}..."
                    play sound "audio/sfx_impact_thud.ogg" volume 0.5
                    play music torturecombo fadeout 0.2 fadein 0.2
                    if meme:
                        play sound "audio/sfx_meme_boing3.ogg"
                    if sexcg:
                        show basement dark:
                            yalign 0.0
                        hide ren
                        show strade night2 noncon special
                        with vpunch
                        "He shoved me down, under his lap- under..."
                    else:
                        hide ren
                        show black with vpunch
                        "He shoved me down, under his exposed erection."
                    "I yelped in surprise, and he took that as his opening."
                    if sexcg:
                        scene black with eyedissolve_close
                    "He wasted no time pushing his entire length down my throat with another shameless groan."
                    if day1throat:
                        "I gagged around him as the injury in my mouth reopened."
                    else:
                        "I gagged around him, arching at the sudden invasion."
                    "Some part of me wanted to bite him."
                    "But I couldn't. I was too afraid..."
                    "That's what I told myself."
                    "I lurched and squirmed again as he started to thrust."
                    s night horny2 "Come on Ren, you don't have to stop~"
                    "His hands returned to my hips, hesitantly at first."
                    "Then a slow pump accompanied by a shaky breath."
                    s "I bet you can feel it, right?"
                    s "When [player_name] gags?"
                    "Rough hands grabbed my chest, and he slammed into my throat."
                    $ stat_sanity -= 2
                    "My entire body convulsed, as if on command." with vpunchtiny
                    r horny "Hng..."
                    "I could feel Strade's laugh in my mouth."
                    $ stat_health -= 3
                    "Claws tightened and Ren stopped holding back." with vpunchtiny
                    "Pinned under and between both of them, I was smothered."
                    "I tried to sneak gasps of air between Strade's thrusts, but it wasn't enough."
                    "Twisting and twitching, my body didn't seem to be mine any more."
                    "Strade grabbed my throat and forced himself deeper." with vpunchtiny
                    $ stat_sanity -= 2
                    "Played like an instrument, my muscles constricted and clamped down on Ren." with vpunchtiny
                    r horny2 "F-fuck..."
                    s night horny2 "Hah..."
                    "Neither of them were holding back any more."
                    "My opportunities to breathe were all but gone."
                    "I started to feel lightheaded as my body was brutalized."
                    "Then I started to notice panting... and growling."
                    "Between my legs, Ren felt larger and harder."
                    $ stat_health -= 3
                    "With a grunt that didn't sound entirely human, he dug his claws in and started to cum." with vpunchtiny
                    "My attention was torn from Ren as Strade moaned above me."
                    "I was compressed from both ends as they both shoved themselves as deep as possible." with vpunchtiny
                    "I could feel their loads filling me."
                    "I weakly swallowed, trying to get access to air instead."
                    $ stat_sanity -= 6
                    "Until..."
                    camera:
                        linear 0.5 blur 30
                    stop music fadeout 0.5
                    "I couldn't hear them any more."
                    pause 0.5
                    play music suspensenight fadein 0.5
                    show basement dark:
                        yalign 0.0
                    show strade night2 noncon smirk:
                        ycenter 0.4
                    show ren noncon after:
                        ycenter 2.0
                    with Dissolve(1.0)
                    "I don't know when I started breathing again."
                    camera:
                        linear 0.5 blur 0
                    "But as I did, the pain came back."
                    "Along with the sensation of liquids running down my face and legs, cooling."
                else:
                    "Why..?"
                    "Strade hurt me so much more, but something about this was..."
                    "So wrong."
                    p "Ren, please! You don't-"
                    $ stat_health -= 3
                    $ stat_sanity -= 5
                    show ren noncon2 choke:
                        easein 0.1 zoom 1
                        easein 0.1 zoom 1.05
                    play sound "audio/sfx_clothing_short.ogg"
                    "His hand moved to my neck and dug into my throat." with vpunch
                    r "SHUT UP!"
                    "He was bucking into me at a rough and careless pace now."
                    "He was panting and... growling."
                    "He started to feel larger and harder inside me."
                    "I twisted in pain beneath him."
                    show ren noncon2 nut
                    play sound "audio/sfx_impact_slap.ogg"
                    "Suddenly, both of his hands slapped onto my hips." with vpunch
                    $ stat_health -= 3
                    $ stat_sanity -= 5
                    "I cried out as his claws dug deep into my flesh." with vpunchtiny
                    "He pulled me bruisingly against himself as he came."
                    "For what felt like ages, he just panted and twitched inside me."
                    show ren noncon after:
                        ycenter 0.8
                    with quickdissolve
                    show basement dark:
                        easein 0.2 ypos 350
                    show ren noncon after:
                        easein 0.2 ycenter 0.5
                    play music suspensenight fadeout 0.2 fadein 0.2
                    "Then, finally, he huffed and pulled out painfully."
                    "He hurriedly pulled his pants back up and refused to look at me."
                    show basement dark:
                        yalign 0.5
                        easein 0.2 ypos 1050
                    show ren noncon after:
                        easein 0.2 ycenter 2.0
                    show strade night2 noncon smirk:
                        ycenter -1.0
                        easein 0.2 ycenter 0.4
                    pause 0.2
            else:
                show basement dark:
                    easein 0.2 ypos 1050
                show strade night2 lookup:
                    ycenter -2.0
                    easein 0.2 ycenter 0.4
                show ren noncon reluctant:
                    easein 0.2 ycenter 2.0
                s "Come on, don't act like that."
                s night2 noncon smirk "I've seen you with the videos~"
                show basement dark:
                    easein 0.2 ypos 350
                show strade night2 lookup:
                    easein 0.2 ycenter -2.0
                show ren noncon reluctant:
                    easein 0.2 ycenter 0.5
                "I expected Ren to argue, protest... anything."
                "But he didn't."
                show basement dark:
                    easein 0.2 ypos 1050
                show strade night2 lookup:
                    ycenter -2.0
                    easein 0.2 ycenter 0.4
                show ren noncon reluctant:
                    easein 0.2 ycenter 2.0
                s "Now you can have it in real time."
                s "You can feel the skin under your nails."
                s night2 noncon smirk "And smell the blood..."
                show basement dark:
                    easein 0.2 ypos 350
                show strade night2 lookup:
                    easein 0.2 ycenter -2.0
                show ren noncon away nolegs:
                    easein 0.2 ycenter 0.5
                p "Ren!?"
                show basement dark:
                    easein 0.2 ypos 900
                show ren noncon away nolegs:
                    easein 0.2 ycenter 0.8
                pause 0.2
                show ren noncon2:
                    ycenter 0.5
                with quickdissolve
                play music torturenight3 fadeout 0.2 fadein 0.2
                "He dropped to his knees above me, straddling my waist."
                if ren_love >= 3:
                    r "This will hurt... it has to."
                    r noncon2 shame "If I don't, he'll just do worse."
                else:
                    r noncon2 shame "Just... Shut up."
                "His voice was flat and defeated."
                "I tried to push him away with my bound wrists, but Strade kicked them away." with vpunch
                "The situation became clear."
                "I wasn't going to be allowed to fight back."
                show ren noncon2 claws
                "I watched him position his hand over my chest."
                "Light from the staircase was glinting off his electric collar."
                "He can't stop this any more than I can..."
                $ stat_health -= 1
                $ stat_sanity -= 5
                show effect_bloodsplatter onlayer transient
                show ren noncon2
                "His claws raked across my chest." with vpunch
                "I knew he was trying to make it a little easier for me..."
                "I clenched my jaw and tried not to cry out."
                show ren noncon2 claws
                "As I adjusted to the pain and focused on him, I realized he was shaking slightly."
                "His breath was uneven."
                "Some tiny voice at the back of my head told me to comfort him."
                "I tried to bring my arms in front of me again, imagining a light touch may be reassuring."
                show ren noncon2 pin:
                    truecenter
                    zoom 1
                    easein 0.1 zoom 1.05
                play sound "audio/sfx_clothing_short.ogg"
                "A clawed hand shot out and pinned my arms back down above my head." with vpunchtiny
                "I laid there, paralyzed and shocked into silence."
                "His hesitation seemed to evaporate."
                "His hand stayed on my bandaged arm, and squeezed."
                "I yelped at the unexpected assault, and his hand only tightened."
                p "Ren... my arm, that hurts..."
                "I wanted to believe it was a mistake."
                $ stat_health -= 2
                show ren noncon2 mangle
                show effect_bloodsplatter_thick onlayer transient
                play sound "audio/sfx_gore_wet.ogg"
                "I was answered with another slash across my chest." with vpunchtiny
                show ren noncon2 pin:
                    easein 0.1 zoom 1.0
                if crier >= 1:
                    "Hot tears pricked the corners of my eyes."
                else:
                    "My stomach felt like a stone."
                "Why..?"
                "Strade hurt me so much more, but something about this was..."
                "So wrong."
                p "Ren, please! You don't-"
                $ stat_health -= 1
                $ stat_sanity -= 5
                show ren noncon2 mangle2
                play sound "audio/sfx_clothing_short.ogg"
                "His hand moved to my neck and dug into my throat." with vpunchtiny
                r "SHUT UP!"
                "I thought I heard him... growl."
                "I twisted in pain beneath him."
                show ren noncon2 choke2:
                    easein 0.1 zoom 1.05
                "His other hand wrapped around my neck." with vpunch
                $ stat_health -= 1
                $ stat_sanity -= 2
                if meme:
                    play sound "audio/sfx_meme_squeeze.ogg"
                else:
                    play sound "audio/sfx_squeeze.ogg"
                "His claws dug deeper as he pushed, squeezing my windpipe."
                show black:
                    alpha 0
                    linear 5.0 alpha 0.5
                "I began to panic, unable to breathe."
                "My body bucked, but he didn't budge." with vpunchtiny
                $ stat_health -= 2
                $ stat_sanity -= 3
                show ren noncon2 choke2:
                    easein 0.1 zoom 1.1
                play sound "audio/sfx_clothing_short.ogg"
                if lover > 5:
                    show basement dark:
                        easein 0.2 ypos 1050
                    show strade night2 lookup:
                        ycenter -2.0
                        easein 0.2 ycenter 0.4
                    show ren noncon reluctant:
                        easein 0.2 ycenter 2.0
                    "I kept squirming away from Ren and into Strade's lap." with vpunchtiny
                    s night2 noncon "Oh..."
                    "I felt Strade's fingers slide over the sides of my face."
                    if achievement.has("ach_threes_a_crowd") != True:
                        $ persistent.ach_threes_a_crowd = True
                        $ achievement.grant("ach_threes_a_crowd")
                        $ renpy.notify("{image=diamond} Achievement Unlocked: THREE'S A CROWD")
                        init:
                            $ achievement.register("ach_threes_a_crowd")
                            $ achievement.sync()
                            $ renpy.save_persistent()
                            if persistent.ach_threes_a_crowd == True and achievement.has("ach_threes_a_crowd") != True:
                                $ achievement.grant("ach_threes_a_crowd")
                                $ achievement.register("ach_threes_a_crowd")
                                $ achievement.sync()
                    "He starting petting me as Ren's grip only got tighter." with vpunchtiny
                    camera:
                        linear 1 blur 30
                    "I could feel my body getting weaker."
                    "I tried to call out to Strade."
                    "But nothing would come out."
                    "His fingers on my face, in my hair..."
                    "The claws on my throat."
                    scene black with eyedissolve_close
                    "Everything went dark."
                    s night question "Okay Ren, that's enough."
                    "For a few agonizing seconds, it seemed like he wasn't going to let go."
                    camera:
                        linear 0.1 blur 0
                    scene basement dark:
                        ypos 1050
                        easein 0.2 ypos 900
                    show ren noncon2 closed:
                        ycenter 2.0
                        easein 0.1 ycenter 0.5
                    with eyedissolve_open
                else:
                    "I thrashed against him, but his grip only got tighter." with vpunchtiny
                    "The adrenaline of my terror began to lose against the weakness of my suffocation."
                    camera:
                        linear 1 blur 30
                    "My fighting faded into twitching as my vision started to narrow."
                    hide strade
                    s night question "All right, that's enough."
                    s "I still want to have some fun tomorrow."
                    "For a few agonizing seconds, it seemed like he wasn't going to let go."
                    show ren noncon2 closed:
                        easein 0.1 zoom 1
                    camera:
                        linear 0.1 blur 0
                    show black:
                        linear 0.1 alpha 0
                "But then, suddenly he did."
                hide black
                play music suspensenight fadeout 0.2 fadein 0.2
                "And we both started gasping for air."
                show basement dark:
                    easein 0.2 ypos 1050
                show strade night2 noncon lookup:
                    ycenter -2.0
                    easein 0.2 ycenter 0.4
                show ren noncon away nolegs:
                    easein 0.2 ycenter 2.0
                s "Haha!"
                s "Were you going to keep going?"
                show basement dark:
                    easein 0.2 ypos 350
                show strade night2 lookup:
                    easein 0.2 ycenter -2.0
                show ren noncon away nolegs:
                    easein 0.2 ycenter 0.5
                "Ren refused to look at me or Strade."
            if sanity <= 0 or health <= 0:
                s "Hmm."
                s "[player_name] doesn't look so good."
                s "Ren, go back upstairs."
                if health <= 0:
                    "I tried to stay conscious."
                    "But I couldn't."
                    stop music fadeout 0.5
                    show black with eyedissolve_close
                    hide ren
                    r scared "W-wait! I didn't do that, did I!?"
                    "Their voices continued, but I couldn't understand the words any more."
                    stop ambient fadeout 0.5
                    jump renstradehealthdeath
                else:
                    show ren noncon away nolegs at leaveleft
                    hide ren
                    camera:
                        linear 0.5 blur 20
                    "The shorter man wasted no time obeying."
                    "I couldn't think anymore."
                    "Everything went dark."
                    stop music fadeout 0.5
                    stop ambient fadeout 0.5
                    show pitchblack onlayer screens zorder 200 with quickdissolve
                    camera:
                        blur 0
                    pause 2.0
                    show basement -dark
                    scene pitchblack
                    hide pitchblack onlayer screens with quickdissolve
                    jump nightsanitydeath
            s "Well?"
            "After a few moments of both of us refusing to answer him, he chuckled."
            s night2 noncon lookup "Anyway, you can't leave [player_name] like that."
            show basement dark:
                yalign 0.5
                easein 0.2 ypos 350
            if sex:
                show ren noncon after:
                    zoom 1.0
                    easein 0.2 ycenter 0.5
            else:
                show ren noncon after nolegs:
                    zoom 1.0
                    easein 0.2 ycenter 0.5
            show strade night2 noncon smirk:
                easein 0.2 ycenter -2.0
            pause 0.2
            "Ren let out an aggravated sigh."
            hide ren with quickdissolve
            play sound "audio/sfx_clothing_short.ogg"
            if sex:
                if lover > 5 and ren_love > 1:
                    "He pulled my underwear back onto my body."
                    "And after a second of hesitation, he used his own shirt to wipe my face."
                else:
                    "He pulled my underwear back onto my body, ignoring the mess."
            play sound "audio/sfx_impact_pole.ogg"
            "Then he grabbed my arms and wrenched them, dragging my body back to the pole." with vpunchtiny
            "Despite everything I just experienced, I was still surprised at how strong he was."
            hide strade
            s night question "That's better!"
            $ bound = True
            play sound "audio/sfx_tape.ogg"
            "I felt him cut through the zip tie and replace it with fresh, tight duct tape." with hpunchtiny
            "I didn't have any fight left in me to try anything."
            show basement dark:
                easein 0.2 xalign 0.3
            pause 0.2
            show strade night2 interested at enterright
            s "Relax! You did great!"
            "I knew he sure as hell wasn't talking to me."
            show basement dark:
                easein 0.2 xalign 0.4
            show strade night2 rensmirk:
                easein 0.2 xcenter 0.3
            pause 0.2
            show ren miserable at enterright:
                xcenter 0.7
                yoffset 70
            "Ren didn't answer him, he only seemed eager to leave."
            show ren broken
            s renlove "I love the way you look when you stop pretending."
            r "..."
            s night2 rensmirk "Come on, let's let [player_name] rest, eh?"
            show ren broken at leaveleft
            show strade night2 interested
            hide ren
            pause 0.5
            show strade night2 interested at leaveleft
            hide strade
            stop music fadeout 0.5
            "Ren seemed eager to leave, and Strade followed him soon after."
            show basement dark:
                easein 0.3 xalign 0.5
            play sound "audio/sfx_door_close.ogg"
            if lover > 5 and sex:
                "As they climbed the stairs and shut the door, I felt numb and strange..."
                "I couldn't seem to fully process what happened."
                "I should be mad, right?"
                "I rubbed my thighs together."
                "Parts of me were still tingling..."
            else:
                "As they climbed the stairs and shut the door, I felt numb."
                "Like another dusty tool, forgotten in this basement."
            show basement dark:
                easein_bounce 0.5 yalign 0.6
            "I sighed and leaned against my familiar pole."
            jump night2alone
        else:
            play sound "audio/sfx_door_close.ogg"
            show basement dark:
                easein 0.2 yalign 0.5 xalign 0.5
            pause 0.2
            jump night2alone
    else:
        jump night2alone

label knifeattackren:
    show basement dark:
        yalign 0.2
        easein 15.0 zoom 0.9
    show ren pill:
        easein 15.0 zoom 1.05
    show black behind ren:
        alpha 0
        linear 15.0 alpha 1.0
    "As he got closer, I reached under my thigh to grasp the knife I'd hidden."
    "If he won't help me escape, he's too far gone."
    "My fingers closed around the handle."
    "He's another barrier to freedom."
    show basement dark:
        easein 0.1 zoom 0.8
    show ren pill:
        easein 0.1 zoom 1.2
    pause 0.1
    hide black
    show black
    pause 0.2
    play sound "audio/sfx_knife_swing.ogg"
    show attack_slash
    "I lunged at him with all the strength and speed I could muster."
    pause 1
    hide ren
    hide basement
    show basement dark behind black
    hide attack_slash
    show ren hit behind black:
        truecenter
        zoom 1.2
        easein 0.1 zoom 1
    hide black with Dissolve(0.1)
    if achievement.has("ach_dick_move") != True:
        $ persistent.ach_dick_move = True
        $ achievement.grant("ach_dick_move")
        $ renpy.notify("{image=diamond} Achievement Unlocked: DICK MOVE")
        init:
            $ achievement.register("ach_dick_move")
            $ achievement.sync()
            $ renpy.save_persistent()
            if persistent.ach_dick_move == True and achievement.has("ach_dick_move") != True:
                $ achievement.grant("ach_dick_move")
                $ achievement.register("ach_dick_move")
                $ achievement.sync()
    "He stumbled back."
    "He moved so quickly. I barely got him."
    r "..."
    play music renattack fadeout 0.2 fadein 0.2
    r hitready "You..."
    $ stat_health -= 5
    show ren attackpole
    show basement dark:
        easein 0.2 yalign 0.4
    play sound "audio/sfx_impact_pole_heavy.ogg"
    "He leapt and slammed me against the pole." with vpunchhard
    r "I WAS HELPING YOU!"
    show ren attackpole2
    "I gripped the knife and tried to get it between us."
    $ stat_health -= 1
    show ren attackpole
    play sound "audio/sfx_knife_drop.ogg"
    "A clawed hand slashed at my wrist, and the knife fell uselessly to my side." with hpunch
    $ stat_health -= 2
    show effect_bloodsplatter onlayer transient
    show ren attackpole:
        truecenter
        easein 0.1 zoom 1.1
    play sound "audio/sfx_impact.ogg"
    "I couldn't react before another blow landed on my chest." with vpunch
    show basement dark:
        easein 0.2 yalign 0.2
    "I slid down to the ground, trying to shield myself from his attacks with my arms."
    $ stat_sanity -= 5
    $ stat_health -= 5
    show black
    play sound "audio/sfx_impact_thud.ogg"
    "A hand lashed out and grabbed my head, then slammed it into the concrete floor." with vpunchhard
    if sanity <= 0 or health <= 0:
        if health <= 0:
            play music ren fadeout 0.2 fadein 0.2
            r scared "Wait..."
            r "... [player_name]..?"
            jump renstradehealthdeath
        else:
            play music ren fadeout 0.2 fadein 0.2
            r scared "Wait..."
            r "... [player_name]..?"
            stop music fadeout 0.5
            stop ambient fadeout 0.5
            show pitchblack onlayer screens zorder 200 with quickdissolve
            pause 2.0
            show basement -dark
            hide pitchblack onlayer screens with quickdissolve
            jump nightsanitydeath
    show basement dark:
        yalign 0
    camera:
        blur 30
        linear 0.5 blur 0
    show ren beatdown:
        zoom 1
    show black:
        linear 0.5 alpha 0
    pause 0.5
    hide screen bar_HP
    hide screen bar_sanity
    menu:
        "Beg him to stop":
            p "Wait! Stop!"
            $ stat_health -= 2
            label strugglerenlose2:
            show ren beatdown hold
            play sound "audio/sfx_impact_heavy.ogg" volume 0.5
            "A balled fist hit me in the gut." with vpunch
            "I wheezed, trying to speak."
            p "Please... Ahh... You win! I-"
            $ stat_health -= 2
            show ren beatdown angry
            "I screamed as his claws dug into my bandaged arm." with vpunch
            if meme:
                r beatdown hold "You THING!"
                r beatdown angry "CREATURE!"
                r "BASTARD!"
            else:
                r beatdown hold "You think you can try to kill me, and then call 'time out'?"
            if health <= 0:
                if health <= 0:
                    p "Uhn..."
                    play music ren fadeout 0.2 fadein 0.2
                    scene black with eyedissolve_close
                    r scared "Wait..."
                    r "... [player_name]..?"
                    jump renstradehealthdeath
            if meme:
                p "Damn, Ren. Geez."
                r beatdown angry "Maybe I {i}should{/i} let Strade finish you off."
            else:
                "He practically hissed through his teeth."
                r beatdown angry "Or maybe I {i}should{/i} let Strade finish you off."
            r beatdown cruel "He can cut little bits off you and make you swallow them."
            if meme:
                r "And I'll be sitting upstairs in a bubble bath, with the really REALLY good stuff."
                r "I'll take out the brightening shampoo and expensive conditioner,"
                r "And of course a strawberry shower steamer."
                p "Uh-"
                r "I know it's a bath, but bath bombs always fuck up my tail."
                r "So I'll take out the shower steamer and put it on the corner, and just get nice and wet."
                r beatdown cruel2 "I'll get my little inflatable pillow so I can lean back!"
                p "Ren-"
                r "Then I'll get the RGB lamp from my room and put it on the counter."
                r "Strade said I can't have candles because he doesn't trust me with fire yet,"
                r "But the RGB is honestly better with the lights off anyway."
                r "And then I'll-"
            else:
                r "And I'll be sitting upstairs in a bubble bath, listening to you cry and choke..."
                r "And when you finally stop, I'll make some fucking popcorn."
                r beatdown cruel2 "-Did you know he has cameras down here?"
                if sex:
                    r "He's gonna watch you scream and bleed to death on repeat while he jacks off."
                else:
                    r "He's gonna watch you scream and bleed to death over and over."
            show ren beatdown surprise
            play music torturenight1 fadeout 0.2 fadein 0.2
            if meme:
                pass
            else:
                "A laugh from the stairs interrupted us both."
            show ren beatdown surprise:
                easein 0.2 xcenter 0.8
            show basement dark:
                yalign 0
                easein 0.2 xalign 0.4
            show strade night2 oversee behind ren:
                xcenter -0.3
                easein 0.2 xcenter 0.25
            if meme:
                s "What are you two FUCKING talking about?"
            else:
                s "You're being cruel, Ren~"
            show strade night2 oversee
            "We both stared, paralyzed by the third figure emerging from the darkness."
            s "So,"
            s night2 oversee happy "What's going on?"
            "His eyes were locked on Ren. The question wasn't for me."
            r beatdown surprise2 "I-"
            r "[player_name] tried to kill me..."
            show ren beatdown fear
            s night2 oversee surprised "Really?"
            show strade night2 oversee mc
            "Strade gave me an appraising glance, but kept his attention on Ren."
            s -mc "Hmm."
            show ren beatdown surprise
            s night2 oversee surprised "Why would [player_name] try to kill you?"
            show strade night2 oversee mc
            "This time he focused on me."
            hide screen bar_HP
            hide screen bar_sanity
            menu:
                "Blame Ren":
                    show ren beatdown consider2:
                        easein 0.2 xcenter 0.6
                    show basement dark:
                        yalign 0
                        easein 0.2 xalign 0.5
                    show strade night2 oversee mc behind ren:
                        easein 0.2 xcenter 0.1
                    $ rengrudge = True
                    p "He wouldn't help me..."
                    p "I'm just trying to get out of here!"
                    show ren beatdown hold
                    p "You're both insane and I don't want to die!!!"
                    "Adrenaline was still pumping through my system."
                    "It made my thoughts spill out before I could censor them."
                "Blame Strade":
                    show ren beatdown consider:
                        easein 0.2 xcenter 0.6
                    show basement dark:
                        yalign 0
                        easein 0.2 xalign 0.5
                    show strade night2 oversee mc behind ren:
                        easein 0.2 xcenter 0.1
                    p "Because you kidnapped me! You tortured me and left me in this fucking basement!"
                    p "You're going to kill me if I don't do something!"
                    "Mixed emotions battled with the adrenaline inside me."
                    show ren beatdown consider3
                    p "It wasn't... his fault."
                    p "I just don't want to die..."
                "Blame fear":
                    show ren beatdown consider:
                        easein 0.2 xcenter 0.6
                    show basement dark:
                        yalign 0
                        easein 0.2 xalign 0.5
                    show strade night2 oversee mc behind ren:
                        easein 0.2 xcenter 0.1
                    p "I was {i}scared!{/i}"
                    p "You're gonna fucking kill me!"
                    p "I had to do something, anything."
                    "Something about seeing Ren just as scared of Strade..."
                    "Sent a wave of regret through me."
                    show ren beatdown consider3
                    p "It wasn't his fault. He didn't do anything."
                    p "I just don't want to die down here..."
                "Fall apart" if crier > 1:
                    show ren beatdown consider:
                        easein 0.2 xcenter 0.6
                    show basement dark:
                        yalign 0
                        easein 0.2 xalign 0.5
                    show strade night2 oversee mc behind ren:
                        easein 0.2 xcenter 0.1
                    p "I didn't mean to!"
                    p "I- I never wanted to hurt anyone!"
                    "My voice shook, and tears started to fall."
                    p "You're gonna kill me, you're gonna hurt me more and kill me!"
                    p "And I just..."
                    p "Had to do something... But I didn't mean..."
                    p "I'm sorry... I'm sorry! I'm sorry!"
                "???" if crier <= 1:
                    pass
            show ren beatdown fear:
                easein 0.2 xcenter 0.8
            show basement dark:
                yalign 0
                easein 0.2 xalign 0.4
            show strade night2 oversee laugh behind ren:
                easein 0.2 xcenter 0.25
            "Strade's laugh abruptly cut off my train of thought."
            s -laugh "Maybe I've asked my question wrong."
            s night2 oversee serious "Ren."
            s "Why would [player_name] {i}be able{/i} to try to kill you?"
            show ren beatdown fear:
                easein 0.5 xcenter 0.6
            show basement dark:
                yalign 0
                easein 0.5 xalign 0.5
            show strade night2 oversee serious behind ren:
                easein 0.5 xcenter 0.1
            r "..."
            r beatdown fear2 "I..."
            r beatdown resign "Because I came down into the basement... while you have a 'guest'."
            s -serious "That's right."
            show ren beatdown fear:
                easein 0.2 xcenter 0.8
            show basement dark:
                yalign 0
                easein 0.2 xalign 0.4
            show strade night2 oversee surprised behind ren:
                easein 0.2 xcenter 0.25
            s "And why would you do that?"
            show strade night2 oversee serious
            if rengrudge:
                r beatdown fear2 "I don't know."
                r beatdown consider2 "It was a mistake."
            else:
                r beatdown fear2 "I just..."
                r "{size=15}Wanted to talk to somebody...{/size}"
            show strade night2 oversee thinking
            "Strade took a moment to think about Ren's reply."
            show ren beatdown surprise
            s night2 oversee serious "You were lonely, weren't you?"
            show ren beatdown fear:
                easein 0.5 xcenter 0.6
            show basement dark:
                yalign 0
                easein 0.5 xalign 0.5
            show strade night2 oversee serious behind ren:
                easein 0.5 xcenter 0.1
            r "..."
            s -serious "Ah, yes."
            s "You were lonely, and you came to speak to [player_name]."
            show ren beatdown shame
            s night2 oversee surprised "Only to be attacked!"
            s -surprised "I can see why you'd be angry."
            r "..."
            show ren beatdown fear
            s night2 oversee mc "I think you should finish this fight."
            r beatdown fear2 "Wh-"
            s night2 oversee command "It wouldn't be right for me to take it from you, after all that."
            show strade night2 oversee
            if rengrudge:
                r "I..."
                r beatdown shame "I {i}am{/i} angry... but..."
            else:
                r beatdown surprise2 "Wait! I don't want to kill [player_name]."
                r beatdown shame "Not really..."
            s night2 oversee command "It'll be easy."
            show ren beatdown fear
            play music torturenight2 fadeout 0.2 fadein 0.2
            s "Just put your teeth on [player_name]'s neck."
            p "Hold on! Wait a minute!"
            r beatdown fear2 "Please, Strade, I don't want to..."
            s night2 oversee surprised "Just a moment ago, you seemed to very much want to."
            r beatdown shame "I was just-"
            show ren beatdown cry
            s night2 oversee serious "Put your teeth. On [player_name]'s neck."
            r "..."
            show ren beatdown cry2
            if not rengrudge:
                r "{size=10}... I'll make it fast.{/size}"
            p "W-wait!!!"
            "I struggled against Ren's surprisingly tight grip again." with hpunchtiny
            show ren beatdown cry2:
                easein 0.2 zoom 1.2
            show basement dark:
                yalign 0.0
                easein 0.2 zoom 0.95
            show strade night2 oversee serious behind ren:
                yalign 1.0
                easein 0.2 zoom 0.95
            scene black with quickdissolve
            "He lowered his mouth to my neck."
            "I could feel his teeth trembling against my skin."
            p "REN! PLEASE!"
            "For a moment, I only felt Ren's breath and a warm drop on my neck."
            $ stat_health -= 100
            $ stat_sanity -= 100
            hide black
            show black
            show effect_bloodsplatter_thick onlayer transient
            play sound "audio/sfx_gore_bite.ogg"
            "Then fangs plunged into my throat and clamped down." with vpunchtiny
            show black:
                linear 1 alpha 0
            show basement dark:
                yalign 0
                zoom 0.8
                easein 1 zoom 1
            show ren beatdown kill:
                zoom 1.3
                xcenter 0.65
                easein 1 zoom 1
            show strade night2 oversee kill behind ren:
                zoom 1.2
                xcenter 0.25
                easein 1 zoom 1
            play sound "audio/sfx_gore_wet.ogg"
            "In the next moment, a massive chunk of my neck was torn away."
            stop music fadeout 0.5
            stop ambient fadeout 0.5
            scene red with dissolve
            "He held me down as I bled out onto the floor."
            $ deathmessage = "You bit off more than you could chew"
            $ persistent.endings.add("You bit off more than you could chew")
            $ persistent.deathcounter += 1
            $ persistent.deathtokens += 1
            $ renpy.save_persistent()
            jump death
        "Keep fighting":
            "I can't give up!"
            $ stat_health -= 5
            show ren beatdown hold
            play sound "audio/sfx_impact.ogg"
            if meme:
                p "Augh!" with vpunch
                r beatdown " "
                show ren beatdown angry
                $ stat_health -= 1
                $ stat_health += 1
                play sound "audio/sfx_impact_thud.ogg"
                p "Urgh!" with vpunch
                r beatdown " "
                show ren beatdown angry
                $ stat_health -= 1
                $ stat_health += 1
                play sound "audio/sfx_impact.ogg"
                p "Re-" with vpunch
                r beatdown "I'm not-"
                show ren beatdown angry
                $ stat_health -= 1
                $ stat_health += 1
                show effect_bloodsplatter onlayer transient
                play sound "audio/sfx_impact_thud.ogg"
                p "*Cough* Ren!" with vpunch
                r beatdown "-Taking any shit-"
                show ren beatdown angry
                $ stat_health -= 1
                $ stat_health += 1
                show effect_bloodsplatter onlayer transient:
                    xalign 0.5
                    yalign 0.5
                    zoom 1.5
                play sound "audio/sfx_impact.ogg"
                p "Time out!" with vpunch
                r beatdown "-This time!!!"
                show ren beatdown angry
                $ stat_health -= 1
                $ stat_health += 1
                show effect_bloodsplatter_thick onlayer transient:
                    xalign 0.5
                    yalign 0.5
                    zoom 1.5
                play sound "audio/sfx_impact_thud.ogg"
                p "*Gurgle*" with vpunch
                p "Time out... Hold on..."
                show ren beatdown hold
                p "Chill, chill!"
                p "*Cough* You got me, okay?"
                r "..."
                r beatdown cruel "{w=0.5}{nw}"
                show ren beatdown
                p "NO!"
                show ren beatdown cruel
                $ stat_health -= 1
                $ stat_health += 1
                play sound "audio/sfx_impact.ogg"
                show effect_bloodsplatter onlayer transient:
                    xalign 0.5
                    yalign 0.5
                    zoom 1.5
                r "{size=15}{i}We can pick this up in about four years.{/i}{/size}" with vpunch
                show ren beatdown angry
                p "What does that even mean..."
            "I screamed as he dug his claws into my bandaged arm." with vpunch
            "But I kept searching the floor with my free hand for the knife."
            r beatdown angry "I'm gonna kill you MYSELF!"
            "My fingers connected with the grip and adrenaline surged through my body."
            show bar_stomp_1 behind ren at bar_renfight_1_transform
            show bar_stomp_2 behind ren at bar_renfight_2_transform
            show ren knifestruggle
            play sound "audio/sfx_impact_slap.ogg"
            "I slammed the blade towards him." with vpunch
            show ren knifestruggleanim
            play music struggle
            if persistent.timermenus:
                hide screen bar_HP
                hide screen bar_sanity
                window hide
                $ renpy.choice_for_skipping()
                $ _skipping = False
                show screen struggle(5.0,1.0,"Struggle!","strugglerenwin","strugglerenlose")
                $ renpy.pause(hard=True)
            else:
                hide screen bar_HP
                hide screen bar_sanity
                menu:
                    "Keep struggling":
                        label strugglerenwin:
                            $ _skipping = True
                            if persistent.timermenus:
                                $ renpy.pause(1.0,hard=True)
                                show screen bar_HP
                                show screen bar_sanity
                            if struggleminute == True and achievement.has("ach_tired_finger") != True:
                                $ persistent.ach_tired_finger = True
                                $ achievement.grant("ach_tired_finger")
                                $ renpy.notify("{image=diamond} Achievement Unlocked: TIRED FINGER")
                                init:
                                    $ achievement.register("ach_tired_finger")
                                    $ achievement.sync()
                                    $ renpy.save_persistent()
                                    if persistent.ach_tired_finger == True and achievement.has("ach_tired_finger") != True:
                                        $ achievement.grant("ach_tired_finger")
                                        $ achievement.register("ach_tired_finger")
                                        $ achievement.sync()
                            hide bar_stomp_1
                            hide bar_stomp_2
                            play music renattack fadeout 0.2 fadein 0.2
                    "Give up":
                        label strugglerenlose:
                            $ _skipping = True
                            if persistent.timermenus:
                                $ renpy.pause(0.5,hard=True)
                                show screen bar_HP
                                show screen bar_sanity
                            if struggleminute == True and achievement.has("ach_tired_finger") != True:
                                $ persistent.ach_tired_finger = True
                                $ achievement.grant("ach_tired_finger")
                                $ renpy.notify("{image=diamond} Achievement Unlocked: TIRED FINGER")
                                init:
                                    $ achievement.register("ach_tired_finger")
                                    $ achievement.sync()
                                    $ renpy.save_persistent()
                                    if persistent.ach_tired_finger == True and achievement.has("ach_tired_finger") != True:
                                        $ achievement.grant("ach_tired_finger")
                                        $ achievement.register("ach_tired_finger")
                                        $ achievement.sync()
                            hide black
                            show ren knifestrugglewin
                            pause 0.5
                            hide bar_stomp_1
                            hide bar_stomp_2
                            play music renattack fadeout 0.2 fadein 0.2
                            show black
                            "My injuries held me back- He tossed my blade far across the basement." with hpunch
                            hide black
                            jump strugglerenlose2
            show basement dark:
                easein 0.2 yalign 1.0 zoom 1.8
            pause 0.2
            show bar_stomp_1 at bar_renfight2_1_transform
            show bar_stomp_2 at bar_renfight2_2_transform
            show ren knifestruggle2
            play sound "audio/sfx_impact_thud.ogg"
            "He blocked the knife but the momentum tossed him to the floor." with vpunch
            "I pushed the knife again, aided by gravity."
            show ren knifestruggle3:
                truecenter
                easein 0.5 zoom 1.05
            show basement dark:
                easein 0.5 yalign 1.0 zoom 1.9
            "I aimed for his heart, closer..."
            show ren knifestruggle3:
                truecenter
                easein 0.5 zoom 1.1
            show basement dark:
                easein 0.5 yalign 1.0 zoom 2.0
            r knifestruggle4 "No... NO!!!"
            if fighter > 1:
                "Closer..."
            else:
                "He's shaking..."
                "Can I really do this?"
            $ stat_health -= 5
            hide black
            play sound "audio/sfx_impact_thud.ogg"
            show black with hpunchhard
            stop music
            hide bar_stomp_1
            hide bar_stomp_2
            "Something smashed into my side with the force of a sledgehammer."
            hide black
            camera:
                blur 50
            show basement dark:
                yalign 0.1
            show ren down:
                xcenter 0.8
                yalign 1.0
            show strade night2 oversee axe:
                xcenter 0.3
                yalign 1.0
            with dissolve
            camera:
                linear 2.0 blur 0
            play music torturenight1 fadein 0.5
            "Slowly, I began to register the second figure in the basement."
            "He'd kicked me off."
            s "What were you doing down here?"
            s "I told you it was dangerous."
            r down2 "I..."
            if health < 20:
                s night2 oversee axe2 "Tch. There's blood {i}everywhere{/i}."
                s "[player_name] looks half dead already."
                show ren down3
                s "And now I have to clean up the mess."
            else:
                show ren down3
                s night2 oversee axe2 "And now I have to kill [player_name]."
            show basement dark:
                easein 0.2 yalign 0.0
            show ren down3:
                easein 0.2 xcenter 1.5 yoffset 50
            show strade night2 oversee axe2:
                easein 0.2 xcenter 0.5 yoffset 50
            pause 0.3
            show basement dark:
                yalign 0.0
            show ren down3:
                xcenter 1.5 yoffset 50
            show strade night2 oversee axe2:
                xcenter 0.5 yoffset 50
            show strade night2 oversee axe annoyed:
                yoffset 0
            hide ren
            show bar_stomp_1 at bar_axe_1_transform
            show bar_stomp_2 at bar_axe_2_transform
            play sound "audio/sfx_clothing.ogg"
            "I tried to scramble away, but his foot landed on my gut." with vpunchtiny
            if strade_love > 80:
                s "I {i}really{/i} liked this one, Ren."
            s "I didn't think I would ever have to worry about you fighting with our guests."
            r miserable "I- didn't mean to..."
            s oversee axe chill "I wasn't finished, either."
            s "My ...{i}itch{/i} hasn't been scratched."
            s oversee axe chill ren "Looks like that's your job again, now."
            r scared "Wait! Please!"
            r disgust "You don't have to kill [player_name]! We can... we can just-"
            s oversee axe chill -ren "Say 'goodbye', Ren."
            show strade night2 axe2 with quickdissolve
            "He sighed dejectedly as he raised the axe."
            show black with eyedissolve_close
            r upset "NO!!!"
            "I raised my arms to defend myself one last time."
            $ stat_health -= 100
            $ stat_sanity -= 100
            play sound "audio/sfx_axe_chop.ogg"
            scene red with vpunch
            pause 1.0
            $ deathmessage = "You got the axe"
            $ persistent.endings.add("You got the axe")
            $ persistent.deathcounter += 1
            $ persistent.deathtokens += 1
            $ renpy.save_persistent()
            jump death
label knifeattacknoncon:
    "I have to take matters into my own hands."
    "As Strade bent over me, I slipped my hand out of the loosened tape and grabbed the knife."
    "Adrenaline surged into my body."
    stop music fadeout 0.2
    "Now!"
    show black
    pause 0.2
    play sound "audio/sfx_knife_stab.ogg"
    show attack_slash
    pause 1
    hide ren
    hide basement
    show basement dark behind black:
        xalign 0.3
    hide attack_slash
    show strade night2 stabbed behind black:
        truecenter
        zoom 1.2
        easein 0.1 zoom 1
    hide black with Dissolve(0.1)
    play music reversal1 fadein 0.5
    "My blade sank into flesh. He staggered away from me."
    s night2 stabbed2 "!!!"
    "My animal instinct screamed in success."
    "But my mind caught up a split second later, noticing that I hadn't hit anything vital."
    show strade night2 stabbed lookright:
        easein 0.2 xcenter 0.3
    show basement dark:
        easein 0.2 xalign 0.4
    show ren stabshock:
        xcenter 1.2
        yoffset 70
        easein 0.2 xcenter 0.8
    p "REN!"
    hide strade
    hide ren
    with quickdissolve
    show basement dark:
        easein 0.2 xalign 0.45 zoom 1.1
    pause 0.2
    show straderen threat:
        xcenter 0.6
        easein 0.1 xcenter 0.5
    play sound "audio/sfx_harp_sting.ogg"
    "He tore the knife from Strade's shoulder and held it up to his neck." with hpunchtiny
    p "Kill him!!!"
    r empty "..."
    show straderen threat2
    p "He'll kill us! {b}REN!{/b}"
    show straderen threat3
    s empty "Ren-"
    p "{size=30}REN!{/size}" with vpunchtiny
    show black behind straderen:
        alpha 0
        linear 0.5 alpha 1
    "A single moment stretched out before me."
    "I swear I could hear both of them breathing."
    show straderen threat4
    "Then, Strade's hand twitched towards his pocket."
    if meme:
        show straderen threat meme
        "{w=0.4}{nw}"
    hide straderen
    show basement dark:
        xalign 0.45
        zoom 1
    show ren kill:
        xcenter 0.6
    show strade night2 killed:
        xcenter 0.35
    show red
    hide black
    play sound "audio/sfx_knife_swing.ogg"
    stop music fadeout 0.2
    pause 0.2
    show ren kill:
        easein 0.2 xcenter 0.7
    show red:
        alpha 1
        linear 0.5 alpha 0
    "In the next moment, his throat was slashed open."
    hide red
    show effect_bloodcough onlayer transient
    show strade night2 killed2:
        easein 0.1 xoffset -10
        easeout 0.1 xoffset 0
    pause 1.0
    show strade night2 killed2:
        easein_expo 0.5 yoffset 400 alpha 0
    play sound "audio/sfx_impact_soft_hit.ogg"
    "We both watched as Strade struggled helplessly, then slumped to the floor." with vpunchtiny
    "Blood dripped from the knife as the reality of the situation sank into our psyches."
    if fighter > 3:
        "The sight of his body ignited a fire in my chest."
        p "Ha... HAHA!"
        p "How does that feel, you fucking bastard!?"
        "Relief washed over me in waves."
        p "Rot in hell!!!" with vpunchtiny
        show ren away:
            easein 1.0 xcenter 0.5
        show basement dark:
            easein 1.0 xalign 0.5
        r "..."
        p "Come on Ren, let's leave this piece of shit where he belongs!"
        r "He's not..."
        p "What?"
        p "Don't tell me you think he's-"
        r away turmoil "No! But..."
        r "He was the only one, he..."
    else:
        p "You... you did it!"
        p "Ren, we're free!"
        show ren away:
            easein 1.0 xcenter 0.5
        show basement dark:
            easein 1.0 xalign 0.5
        r "..."
        "Relief washed over me in waves."
        p "We can leave now!"
        r "And go where?"
        p "What?"
        p "You can come with me!"
        r "Out there... with no money... hiding my tail."
        p "Ren, we can-"
        r away turmoil "With what I am now. He's the only one... he's..."
    r away "He's dead."
    play music renattack fadein 0.2
    r away turn "You... made me kill him."
    p "Wait-"
    r "You did this."
    r away scream "You FUCKED EVERYTHING UP!" with vpunch
    show basement dark:
        yalign 0.3
    show bar_stomp_1 at bar_renattack_1_transform
    show bar_stomp_2 at bar_renattack_2_transform
    show ren knifeattack
    play sound "audio/sfx_impact.ogg" volume 0.5
    "He lunged at me so quickly, I couldn't even move." with vpunchhard
    p "No! Ren! PLEASE, JUST-"
    r knifeattack2 "I should have let him kill you."
    "He pressed the edge of the knife into my neck."
    "My body froze."
    p "I-"
    $ stat_health -= 100
    $ stat_sanity -= 100
    scene red
    play sound "audio/sfx_gore_wet.ogg"
    "The knife slashed through my neck." with hpunch
    "As I grasped uselessly at the severed halves of my throat and sank to the floor." with vpunchtiny
    "I heard a scream like nothing I've ever heard."
    stop music fadeout 0.5
    stop ambient fadeout 0.5
    $ deathmessage = "You led him to bloody freedom"
    $ persistent.endings.add("You led him to bloody freedom")
    $ persistent.deathcounter += 1
    $ persistent.deathtokens += 1
    $ renpy.save_persistent()
    jump death

label night2alone:
    play music basementmusic fadein 1.0
    $ nightsearch_food = True
    $ nightsearch_weapon = True
    $ nightsearch_cabinet_1 = True
    $ nightsearch_cabinet_2 = True
    $ nightsearch_cabinet_3 = True
    if bound:
        hide screen bar_HP
        hide screen bar_sanity
        window hide
        $ renpy.choice_for_skipping()
        $ _skipping = False
        show pitchblack
        show basement dark onlayer farback
        show screen basement_rest(night=2)
        show screen basement_struggle(struggleattempt=0, night=2)
        $ renpy.pause(hard=True)
    else:
        "I sat alone for a moment."
        "Then I pulled my hands from the loosened duct tape and rubbed my wrists."
        if knife:
            "It was so hard to keep my wrists still while Strade was hurting me..."
            "I felt under myself for the comforting presence of the knife."
            "I hope I didn't miss my chance..."
        "I sighed and looked around the empty basement."
        label night2_search:
        hide screen bar_HP
        hide screen bar_sanity
        window hide
        $ renpy.choice_for_skipping()
        $ _skipping = False
        show pitchblack
        show basement dark onlayer farback
        show screen basement_rest(night=2)
        show screen basement_search(night=2)
        $ renpy.pause(hard=True)
label night2_rest:
    hide basement dark onlayer farback
    hide pitchblack
    show basement dark:
        yalign 0.8
        easein_bounce 0.5 yalign 0.9
    pause 0.5
    show basement dark:
        easeout_bounce 1.0 yalign 0.5
    $ _skipping = True
    scene black with eyedissolve_close
    "I closed my eyes and tried to imagine my own bed."
    "That none of this was real."
    "Hard metal and concrete cradled my broken body."
    if painkiller == 1:
        "The painkiller Ren gave me started to work."
        $ stat_sanity += 20
        "I relaxed as the pain of my injuries slowly died down a bit."
        "Eventually, I fell asleep."
    else:
        "And eventually, I fell asleep."
    pause 2.0
    $ stat_health += 10
    $ stat_sanity += 50
    stop music fadeout 0.5
    stop ambient fadeout 0.5
    show pitchblack onlayer screens zorder 200 with quickdissolve
    pause 2.0
    hide pitchblack onlayer screens with quickdissolve
    jump day3
label night2_search_rest:
    hide basement dark onlayer farback
    hide pitchblack
    show basement dark:
        yalign 0.8
        easein_bounce 0.5 yalign 0.9
    pause 0.5
    show basement dark:
        easeout_bounce 1.0 yalign 0.5
    $ _skipping = True
    if bound:
        pass
    else:
        "I shuffled back to the pole and slipped my wrists back into the loose tape."
        "I think I've done everything I can..."
        "I have to bide my time and get some rest."
    scene black with eyedissolve_close
    if painkiller == 1:
        "The painkiller Ren gave me started to work."
        $ stat_sanity += 20
        "I relaxed as the pain of my injuries slowly died down a bit."
        $ stat_health += 10
        $ stat_sanity += 30
        "Eventually, I fell asleep."
    elif painkiller == 2:
        $ stat_sanity += 20
        "The painkillers I took started to work."
        "I relaxed as the pain of my injuries died down."
        if player_name.lower() == "lawrence":
            camera:
                linear 0.5 blur 30
                linear 3.0 blur 0
            "I started to feel a little sick."
            $ sanity -= 20
            "I always seem to take too many..."
            "I let the waves of blurry fragmentation pass through my body."
            $ sanity += 10
            "It's not so bad..."
        else:
            "But a few minutes later, I started feeling sick to my stomach."
            $ stat_sanity -= 20
            "I squirmed uncomfortably."
            "Ugh... I should have listened to the label..."
        $ stat_health += 10
        $ stat_sanity += 30
        "Eventually, I managed to fall into a fitful sleep."
    else:
        "I was so exhausted, I couldn't feel myself falling asleep."
        $ stat_health += 10
        $ stat_sanity += 30
        "I simply drifted into a dark and dreamless sleep."
    stop music fadeout 0.5
    stop ambient fadeout 0.5
    show pitchblack onlayer screens zorder 200 with quickdissolve
    pause 2.0
    hide pitchblack onlayer screens with quickdissolve
    jump day3
label night2_strugglegiveup:
    $ _skipping = True
    hide basement dark onlayer farback
    hide pitchblack
    show basement dark:
        yalign 0.2
        easein_bounce 0.5 yalign 0.5
    pause 0.5
    show screen bar_sanity
    p "Fuck..."
    $ stat_sanity -= 10
    p "FUCK!"
    if sanity <= 0:
        "I couldn't take it anymore."
        "I screamed wordlessly at the ceiling, over and over."
        show basement -dark
        "Until I heard him coming down the stairs."
        show strade surprised at enterleft
        jump healthsanitydeath
    hide screen bar_sanity
    "The tape wasn't budging."
    "All I'm doing is wasting my energy..."
    "I leaned back in defeat."
    jump night2_search_rest
label night2_search_food:
    $ _skipping = True
    hide basement dark onlayer farback
    hide pitchblack
    show basement dark:
        xalign 0.7 yalign 0.6
        easein 0.5 xalign 0.85 yalign 0.75
    pause 0.5
    show basement dark:
        xalign 0.85
        yalign 0.75
    $ nightsearch_food = False
    if sandwich:
        show openfridge
        play sound "audio/sfx_fridge_open.ogg"
        "I opened the little fridge."
        "A single beer and a roast beef sandwich in a plastic bag greeted me."
        hide screen bar_HP
        hide screen bar_sanity
        menu:
            "Eat it":
                $ sandwich = False
                $ sandwich_fridge = True
                if day1throat:
                    "I opened the sandwich and ate it gingerly."
                    "My tongue hadn't really healed yet, but that wasn't going to stop me."
                    "The beer helped wash down the barely chewed bites."
                else:
                    "I was starving and I wasn't going to waste any time."
                    "I ravenously devoured the sandwich, pausing only to wash it down with beer."
                "Before it seemed possible or fair, the food was all gone."
                $ stat_health += 5
                $ stat_sanity += 20
                "I allowed myself a quiet, content sigh."
                hide openfridge
                play sound "audio/sfx_fridge_close.ogg"
                "I placed the empty can and bag back in the fridge and closed it."
                "That's {i}a lot{/i} better."
                jump night2_search
            "Leave it":
                "I can't let him find out I'm walking around down here..."
                hide openfridge
                play sound "audio/sfx_fridge_close.ogg"
                "I sighed and closed the fridge."
                jump night2_search
    else:
        show openfridge
        play sound "audio/sfx_fridge_open.ogg"
        "I checked through the mini fridge."
        hide openfridge
        play sound "audio/sfx_fridge_close.ogg"
        "But there was nothing..."
    jump night2_search

label night2_search_cabinet_1:
    $ _skipping = True
    hide basement dark onlayer farback
    hide pitchblack
    show basement dark:
        xalign 0.5
        yalign 0.6
        easein 0.5 xalign 0.45 yalign 0.7
    pause 0.5
    show basement dark:
        xalign 0.45
        yalign 0.7
    $ nightsearch_cabinet_1 = False
    play sound "audio/sfx_cupboard_open.ogg"
    show opensinkcabinet
    "I limped over to the cabinets and pulled open the one under the sink."
    "Tape..."
    if day2choice == "drill":
        "A bunch of nails and screws..."
    else:
        "I suppressed a shudder at the sight of the nails and screws."
    if talker > 4:
        p "Ugh... Come on!"
        play sound "audio/sfx_cupboard_close.ogg"
        hide opensinkcabinet
        p "Nothing useful..."
    else:
        "Ugh."
        play sound "audio/sfx_cupboard_close.ogg"
        hide opensinkcabinet
        "Nothing I can use."
    jump night2_search
label night2_search_cabinet_2:
    $ _skipping = True
    hide basement dark onlayer farback
    hide pitchblack
    show basement dark:
        xalign 0.4
        yalign 0.4
        easein 0.5 xalign 0.35 yalign 0.35
    pause 0.5
    show basement dark:
        xalign 0.35
        yalign 0.35
    $ nightsearch_cabinet_2 = False
    play sound "audio/sfx_cupboard_open.ogg"
    show opencabinet
    "Rags... jugs of cleaners..."
    "Attachments for power tools."
    play sound "audio/sfx_cupboard_close.ogg"
    hide opencabinet
    "Nothing useful in here."
    jump night2_search
label night2_search_cabinet_3:
    $ _skipping = True
    hide basement dark onlayer farback
    hide pitchblack
    show basement dark:
        xalign 0.53
        yalign 0.53
        easein 0.5 xalign 0.55 yalign 0.6
    pause 0.5
    show basement dark:
        xalign 0.55
        yalign 0.6
    $ nightsearch_cabinet_3 = False
    play sound "audio/sfx_drawer_open.ogg"
    show opendrawer1
    "Plastic cutlery..."
    "Bottle opener..."
    "And-"
    "A bag of zip ties."
    if talker > 4:
        p "Maybe I can actually use these..."
    else:
        "Maybe... these could actually come in handy."
    hide screen bar_HP
    hide screen bar_sanity
    menu:
        "Take some ties":
            $ unhiddenties = True
            "Might as well gather as many tools as possible..."
            play sound "audio/sfx_rummage.ogg"
            "I took a few ties from the bag."
        "Leave them alone":
            "Then again, maybe not."
            "I shoved them back in the drawer."
    play sound "audio/sfx_drawer_close.ogg"
    hide opendrawer1
    jump night2_search
label night2_search_cabinet_4:
    $ _skipping = True
    hide basement dark onlayer farback
    hide pitchblack
    show basement dark:
        xalign 0.56
        yalign 0.53
        easein 0.5 xalign 0.6 yalign 0.6
    pause 0.5
    show basement dark:
        xalign 0.6
        yalign 0.6
    $ nightsearch_weapon = False
    play sound "audio/sfx_drawer_open.ogg"
    show opendrawer2
    "Lots of wrenches."
    "I dug around."
    "Nothing else..."
    play sound "audio/sfx_drawer_close.ogg"
    hide opendrawer2
    jump night2_search

label night2_search_leave:
    $ _skipping = True
    $ nightsearch_stairs = False
    hide basement dark onlayer farback
    hide pitchblack
    show basement dark:
        xalign 0.25
        yalign 0.5
        easein 0.5 xalign 0.1 yalign 0.4
    "I hobbled over to the stairs."
    "They seem steeper than before somehow..."
    "I tried to lift one foot onto a stair."
    "I hissed in pain."
    "I can barely stand, let alone climb stairs."
    "And even if I were to get up there..."
    if brokenleg:
        "I looked down at my broken leg."
    "I bit my lip."
    if talker > 4:
        p "Come on."
        p "Left foot, right foot. Let's go."
        "My body ignored my commands."
        "I knew, deep down, I couldn't."
        "Not when he was up there... waiting."
    else:
        "I don't think I can go up there."
        "Not when I know he's up there... waiting."
    "My shoulders drooped, and I stepped back down to the floor."
    "I just can't."
    jump night2_search
label night2_search_grate:
    $ _skipping = True
    hide basement dark onlayer farback
    hide pitchblack
    show basement dark:
        xalign 0.5
        yalign 0.8
        easein 0.5 xalign 0.5 yalign 1.0
    "I stepped over to the drain in the middle of the floor."
    "Then I bent down, wincing as my knees ached."
    show opendrain
    play sound "audio/sfx_grate_open.ogg"
    "I pulled the cover off the drain."
    hide screen bar_HP
    hide screen bar_sanity
    menu:
        "Take more painkillers" if painkiller < 2:
            $ painkiller += 1
            "I withdrew the bottle of painkillers that Ren showed me earlier."
            "It was hard to read the label in the dark."
            "But I eventually made out the words 'Extra Strength'."
            "It says I should only take one..."
            if talker > 4:
                if joker > 2:
                    p "Sorry Doctor Foxears. I have stab wounds."
                else:
                    p "I think I need more than that."
                    p "I've been {i}stabbed and tortured{/i}."
            else:
                "That's for normal circumstances though."
                "I've been tortured within an inch of my life."
            if achievement.has("ach_ibuprofen_for_breakfast") != True:
                $ persistent.ach_ibuprofen_for_breakfast = True
                $ achievement.grant("ach_ibuprofen_for_breakfast")
                $ renpy.notify("{image=diamond} Achievement Unlocked: IBUPROFEN FOR BREAKFAST")
                init:
                    $ achievement.register("ach_ibuprofen_for_breakfast")
                    $ achievement.sync()
                    $ renpy.save_persistent()
                    if persistent.ach_ibuprofen_for_breakfast == True and achievement.has("ach_ibuprofen_for_breakfast") != True:
                        $ achievement.grant("ach_ibuprofen_for_breakfast")
                        $ achievement.register("ach_ibuprofen_for_breakfast")
                        $ achievement.sync()
            if meme:
                p "Honestly I better eat all the random pills I can for now."
                p "I heard the next game's gonna get weird about that."
            "I shook another pill into my hand and popped it in my mouth."
            "I swallowed it and closed the pill bottle."
            "It should be fine."
        "Hide the knife in the drain" if knife:
            $ knife = False
            $ hiddenknife = True
            "I carefully balanced the knife over the drainpipe."
            "I can't exactly get to it quickly in here..."
            "But at least Strade is never gonna find it."
        "Hide the zip ties in the drain" if unhiddenties:
            $ unhiddenties = False
            $ hiddenties = True
            "I tucked the zip ties into the drain."
            "I have to hand it to Ren, it's a pretty clever hiding spot."
        "Hide the knife and zip ties in the drain" if knife and unhiddenties:
            $ unhiddenties = False
            $ hiddenties = True
            $ knife = False
            $ hiddenknife = True
            "I tucked the zip ties into the drain and carefully balanced the knife over the drainpipe."
            "I felt more relaxed with them both out of sight."
        "Put the cover back":
            pass
    play sound "audio/sfx_grate_close.ogg"
    hide opendrain
    "I put the grate back over the drain."
    jump night2_search
label night2_search_door:
    $ _skipping = True
    hide basement dark onlayer farback
    hide pitchblack
    show basement dark:
        xalign 0.8
        yalign 0.55
        easein 0.5 xalign 1.0 yalign 0.7
    $ nightsearch_door = False
    $ latchdiscovered = True
    "I limped to the door on my right."
    show basement dark:
        xalign 1.0
        yalign 0.7
    "I'd never seen it used."
    "I know the stairs are how I got in, so it's probably not going to help me escape, but..."
    play sound "audio/sfx_sidedoor_open.ogg"
    show opendoor
    "I turned the handle, half expecting it to be locked, but it clicked open."
    scene mancave dark nokeys with dissolve
    "It's so dark in here."
    "I fumbled for a lightswitch for a moment before finding it."
    play sound "audio/sfx_light.ogg"
    show mancave nokeys
    p "That's a little better..."
    "A computer desk... and a very well-used couch."
    if meme:
        "This whole room smells like cum."
    play sound "audio/sfx_sidedoor_close.ogg"
    "I walked into the room and the door closed behind me."
    "In a moment of panic, I hurriedly examined the door-"
    "But it was just a simple drop-latch lock on the inside with me."
    "I sighed in relief."
    "I turned my attention back into the room."
    "Aside from the old couch, there were piles of filming equipment, and of course the computer desk."
    "The computer..."
    "I moved as quickly as my injured legs would allow and sat in the desk chair."
    "I tapped at the keyboard, willing the computer to wake up."
    "Come on... come on!"
    show mancave login
    "There!"
    "My heart dropped at the sight of a login screen."
    p "No, please!"
    "I looked around myself, hoping for a password written on paper."
    "But there was nothing."
    if fighter > 3:
        "I wanted to slam my fists on the table in frustration."
        "But I caught myself."
        "I can't make any more noise."
    else:
        "Why am I so unlucky!?"
        "I dropped my head to the desk."
        if crier > 3:
            p "Of course he wouldn't be that stupid..."
    "And..."
    "I guess I can't connect to the internet and call for help."
    "I sank into the chair in defeat."
    "I guess I'd better go back."
    show mancave nokeys
    "I got up and tried to put the computer chair exactly where I found it."
    show basement dark:
        xalign 1.0
        yalign 0.45
    with dissolve
    play sound "audio/sfx_sidedoor_close.ogg"
    "Then I opened the latch, stepped back into the basement, and let it close quietly behind me."
    "I swallowed my disappointment."
    "I have to find some other way out of here."
    jump night2_search
label day3:
    hide screen basement_struggle
    hide screen basement_struggle_anim
    $ _skipping = True
    $ save_name = "Day Three - " + player_name
    "{nw}"
    play ambient basement fadein 0.5
    play music suspense fadein 0.5
    s loving "Good morning!"
    s -loving "It's time to wake up!"
    if meme:
        scene basement
        show strade rumble
        s "BLAGH!" with vpunch
        p "UGH."
        show strade laughing
        p "That's it."
        p "This is my villain origin story."
        p "I'll see you at the couch."
        s question "Hmm?"
        p "Nothing. Don't worry about it."
    else:
        scene basement
        show strade relaxed
        with eyedissolve_open
        "I opened my eyes slowly, reluctantly."
        "Even the usual rush of terror I felt as I remembered where I was seemed to be muted."
        if health > 40:
            if lover > 4:
                "I was happy to see him."
                "I knew he was going to hurt me, but for some reason the fear wouldn't come like it used to."
            else:
                "The trauma of the last few days had me feeling empty and weak."
        else:
            "I knew my body was falling apart."
            "Maybe I just didn't have anything left to be afraid with anymore."
    s smile "You've lasted a long time!"
    "His voice cut through the fog of my thoughts."
    s bigsmile "I'm very happy for this!"
    if lover > 4:
        "My heart fluttered at his praise."
        "I responded with a weak smile."
    elif joker > 2 and talker > 0:
        p "Well I'm glad {i}you're{/i} having a good time."
        "He only grinned more at my mumbled, sarcastic response."
    else:
        "I didn't even have the energy to groan in reply to his positive energy."
    s lookdown "But..."
    s interested "You're not looking so good."
    s lookdown "Hmm. Your knee is swelling a lot."
    hide screen bar_sanity
    hide screen bar_HP
    menu:
        "\"You drilled a hole in it.\"" if day2choice == "drill":
            $ lover -= 1
            $ joker += 1
            show strade smirk
            "He chuckled quietly."
            s interested "We {i}did{/i} get a little wild yesterday."
        "\"You drove a screw through it.\"" if day2choice != "drill":
            $ lover -= 1
            $ joker += 1
            show strade smirk
            "He chuckled quietly."
            s interested "We {i}did{/i} get a little wild yesterday."
        "\"It really hurts...\"":
            $ crier += 1
            $ fighter -= 1
            if crier > 3:
                "I choked out half a sob."
            s "{nw}"
            $ stat_love += 4
            s question "Is that so?"
            s smirk "It does look very... sensitive."
        "\"Don't touch it!\"":
            $ fighter += 1
            $ stat_love += 4
            "I flinched away from him and tried to tuck my legs into myself."
            show strade smirk
            "He chuckled."
            s question "Have you learned to read my mind?"
        "Stay quiet":
            pass
    "{nw}"
    if strade_love >= 100:
        jump lovedeath
    hide strade with quickdissolve
    show basement:
        easein 0.2 yalign 0.4
    pause 0.2
    show strade close2 chill:
        yalign 0
    with quickdissolve
    if lover > 4:
        "He approached me and crouched down."
        show strade close2 granola give2
        "My breath hitched as he slid his hand over my knee."
    else:
        "I recoiled as he approached me and crouched down."
        if fighter > 0:
            p "Stay away!"
        else:
            p "Please don't..."
        show strade close2 granola give2
        "He ignored my protest and slid his hand over my knee."
    s close2 touch knowing "Still..."
    "The pain blossomed like a flame, even though his touch was feather light."
    s close2 granola give3 "You're doing quite well."

    s close2 concentrating "You are very... ahh... unverwüstlich?"

    s close2 "Robust!"
    if strade_love > 50:
        show strade close2 smile
        "He laughed lightly."
        s close2 warm "You make me forget words."
    else:
        s "I like this about you."
    $ stat_sanity -= 5
    show strade close2 touch smirk
    "He squeezed my knee and I lurched forward in agony." with vpunchtiny
    "I hissed in discomfort as he continued."
    s close2 touch "I want to try something a bit different with you today."
    s close2 granola laugh "Haha, don't make that face!"
    s close2 smile "It will be easy!"
    s close2 concentrating "But first... hmm."
    s close2 pensive "I'll need you off that pole."
    if knife or unhiddenties or not bound:
        "My heart leaped into my throat."
        if not bound:
            "He's gonna notice the loose tape!"
            if knife or unhiddenties:
                "And what's hidden under me..."
    hide strade with quickdissolve
    show basement:
        easein 0.2 yalign 0.5
    pause 0.2
    show strade relaxed
    "My mind raced as he stood up."
    if meme:
        s knowing "It's nearly time for us to get started."
        s "You know the {i}drill{/i}."
        p "That's not funny."
        s smile "Not even a little {i}bit{/i}?"
        p "UGH!"
        s laughing "Bahaha!"
        show strade knowing
        pause 0.2
    else:
        s question "You can be good if I untie you, right?"
        "I immediately nodded in response."
        s knowing "Good!"
    show strade knowing at leaveleft
    hide strade
    "He stepped behind me and grabbed one of my bound arms."
    if bound:
        play sound "audio/sfx_cut.ogg" volume 0.5
        "I felt a cold metal blade slip between my wrists and cut the tape."
        "I shivered."
        "I didn't even notice the knife in his hand before."
    else:
        s interested "Hm?"
        s examining "This tape is barely on there..."
        "I felt him pull it off my wrists."
        s interested "What have you been up to?"
        hide screen bar_HP
        hide screen bar_sanity
        menu:
            "\"Nothing! It just got loose by itself!\"":
                if lie3:
                    if achievement.has("ach_liar_liar") != True:
                        $ persistent.ach_liar_liar = True
                        $ achievement.grant("ach_liar_liar")
                        $ renpy.notify("{image=diamond} Achievement Unlocked: LIAR LIAR")
                        init:
                            $ achievement.register("ach_liar_liar")
                            $ achievement.sync()
                            $ renpy.save_persistent()
                            if persistent.ach_liar_liar == True and achievement.has("ach_liar_liar") != True:
                                $ achievement.grant("ach_liar_liar")
                                $ achievement.register("ach_liar_liar")
                                $ achievement.sync()
                    s threat "..."
                    s knowing "You know, I think I've gotten pretty good at telling when you're lying."
                    s "You've given me a lot of practice."
                elif lie2:
                    s question "Another lie?"
                    s knowing "Well, I suppose I can't blame you."
                else:
                    s "Really?"
                    s loving "I find that a little difficult to believe."
                "He squeezed my arm, and I couldn't tell if he was being playful or threatening."
                s relaxed "But it doesn't really matter."
            "\"I... Uh...\"":
                s "Well?"
                "My mind was racing, but I just couldn't seem to come up with something believable."
                s "{nw}"
                $ stat_love += 3
                s loving "You're bad at lying~"
                if strade_love >= 100:
                    jump lovedeath
                s laugh "Haha!"
                s loving "Well, it doesn't matter anyway."
            "\"I just wanted to move my arms, that's all...\"":
                s "Is that true?"
                p "Y-yes!"
                s loving "Well, it doesn't really matter anyway."
            "Attack him":
                $ fighter += 3
                "I knew I was out of options."
                if knife:
                    "I reached beneath myself to grab the knife."
                "I braced myself against the pole and tried to get to my feet as soon as possible."
                "But my injured body couldn't move fast enough."
                show basement:
                    easeout_expo 0.3 yalign 1.0 zoom 2.0
                pause 0.2
                play sound "audio/sfx_impact_thud.ogg"
                play music torture2 fadeout 0.2 fadein 0.2
                "He kicked my legs out from under me and I crashed back down to the ground." with vpunch
                if knife:
                    play sound "audio/sfx_knife_drop.ogg" volume 0.5
                    "The knife flew from my hand and skittered across the basement floor."
                jump day3_attack
    play sound "audio/sfx_clothing_short.ogg" volume 0.5
    "He gripped my arm and pulled me upwards."
    play sound "audio/sfx_impact_soft.ogg"
    "I stumbled on stiff and injured legs, but he braced me against his body and held me steady."
    s "There you go!"
    if unhiddenties or knife:
        s examining "..."
        play music suspensestrade fadeout 0.2 fadein 0.2
        s knowing "So that's what you've been up to!"
        if knife:
            "I looked down at the floor and saw my previously hidden knife in plain view."
        else:
            "I looked down and saw the zip ties I gathered in plain view."
        "I froze as his grip tightened and he pulled me backwards against him." with vpunchtiny
        "He leaned in and spoke against my ear in a low voice."
        s "I think you're clever. And you're brave."
        s threat "But if you attack me, I'll have to kill you."
        s knowing "I don't want to kill you, yet."
        s "And you don't want to die yet."
        s question "Do you understand?"
        hide screen bar_HP
        hide screen bar_sanity
        menu:
            "Comply":
                $ fighter -= 1
                "I nodded forcefully."
                "I could feel a bead of nervous sweat travelling down my back."
                "His rough stubble grazed my face as he spoke."
                s sadistic "Good."
                $ unhiddenties = False
                $ knife = False
                if fighter > 2:
                    "I clenched my jaw as he pocketed what I'd hidden."
                else:
                    "I suppressed a whine as he pocketed what I'd hidden."
            "Fight":
                $ fighter += 3
                "Lightning surged through my nerves."
                "I don't have a choice anymore."
                play sound "audio/sfx_impact_punch.ogg"
                if knife:
                    "I slammed my elbow into his gut and lunged for the knife." with hpunchtiny
                else:
                    "I slammed my elbow into his gut and tried to find solid footing on my own." with hpunchtiny
                "He grunted in pain behind me."
                "But just as soon as I sensed a spark of hope, he kicked my legs out from under me."
                show basement:
                    easeout_expo 0.3 yalign 1.0 zoom 2.0
                pause 0.2
                play sound "audio/sfx_impact_thud.ogg"
                play music torture2 fadeout 0.2 fadein 0.2
                "My body slammed to the ground." with vpunch
                jump day3_attack
    else:
        hide screen bar_HP
        hide screen bar_sanity
        menu:
            "Attack him":
                $ fighter += 3
                "This might be the only chance I get!"
                play sound "audio/sfx_impact_punch.ogg"
                "I slammed my elbow into his gut and tried to find solid footing on my own." with vpunch
                "He grunted in pain behind me."
                "But just as soon as I sensed a spark of hope, he kicked my legs out from under me."
                show basement:
                    easeout_expo 0.3 yalign 1.0 zoom 2.0
                pause 0.2
                play sound "audio/sfx_impact_thud.ogg"
                play music torture2 fadeout 0.2 fadein 0.2
                "My body slammed to the ground." with vpunch
                jump day3_attack
            "Reason with him" if talker > 3:
                p "Ah, you really don't need to do anything to me today!"
                p "I'm already beat up from yesterday, and..."
                if crier > 3:
                    "My voice wavered."
                    p "You want to get to know me, right?"
                    p "I'll tell you anything you want!"
                elif lover > 4:
                    p "W-we could do something else."
                    p "I'd do whatever you want me to..."
                else:
                    p "If you do anything else, I might die!"
                    p "That wouldn't be any fun... right?"
                s laugh "Hahaha!"
                $ stat_love += 3
                if strade_love >= 100:
                    s loving "Ahh..."
                    s unhinged "I've changed my mind."
                    show basement:
                        easeout_expo 0.3 yalign 0.6
                    pause 0.3
                    play sound "audio/sfx_clothing_short.ogg"
                    "He hastily pushed me back to the ground." with vpunchtiny
                    jump lovedeathalt
                s loving "You are adorable."
                s relaxed "But I can't stop now."
                s unhinged "I've been thinking about what I'm going to do to you all night."
                s sadistic "Now, come on."
            "???" if talker <= 3:
                pass
            "Stay still":
                "I stood up shakily, but his hand never left my arm."
    label day3_saw:

    show basement:
        easein 0.2 xalign 0.7 zoom 1.2
    "He led me to what I thought was a table..."
    show saw zoomed with quickdissolve
    play music suspensestrade fadeout 0.2 fadein 0.2
    "Until I saw from this angle- it was a table saw."
    show saw zoomed:
        easein 0.2 zoom 1.1
    "I instinctively tried to slow down, but he pushed me along until I was standing in front of it." with vpunchtiny
    "My now-familiar sense of panic rose and closed my throat."
    show saw zoomed:
        easein 0.2 xalign 0.7 yalign 0.2 zoom 1.5
    pause 0.2
    show saw:
        xalign 0.5
        yalign 0.5
        zoom 1.0
    "His heavy hand pressed against my back until I was bent over the table." with vpunch
    s question "Do you know what this is?"
    if joker > 3:
        p "If I call it a 'hobby table' can we make crafts instead?"
        "I felt him slap the back of my head playfully." with vpunchtiny
    elif fighter > 2:
        p "You know I know what it is! Stop fucking with me!"
        "I could feel him chuckle against me."
        "I clenched my jaw."
    elif talker > 0:
        p "It's... a tablesaw."
        s surprised "Correct!"
    else:
        "I refused to answer him."
        "He knows I know what it is..."
    s knowing "Well... It's a machine."
    "I felt a finger touch the back of my head."
    s loving "I really love machines. Did I ever tell you that?"
    "The finger started drawing circles absentmindedly on the back of my skull."
    if joker > 2:
        p "No, you should tell me a lot more about it instead of-"
        "He chuckled, but his fingers also clasped the back of my neck."
    s "I like to pull them apart and figure them out."
    s "But there's more to it than that..."
    "His wistful tone felt so out of place, pushed against a motionless saw."
    s knowing "Machines are all made by people."
    s concentrate "For a purpose, a... ah..."
    s surprised "Intention!"
    "He began to stroke my head like some kind of pet."
    if lover > 3:
        "It somehow made me feel a bit more relaxed."
    s loving "I love to look for that intention. The reason people make what they make."
    s "Why they do what they do."
    "I didn't really know what he was trying to say, but I wasn't too eager for him to stop talking."
    s knowing "What do you feel when you look at that blade?"
    if meme:
        p "Like it should have a safety guard?"
        s laugh "Bahaha!"
        s knowing "No, {i}really{/i}."
    hide screen bar_HP
    hide screen bar_sanity
    menu:
        "\"Scared!\"":
            "He laughed."
            s laugh "Well, that's normal I guess!"
        "\"Like it would be really awesome if you didn't turn it on?\"":
            $ joker += 1
            $ crier -= 1
            "His chuckle was quiet and dark."
            s "I feel like you're not listening to me at all~"
        "\"I don't- I don't know!\"":
            $ crier += 1
            "His palm caressed my head."
            s "I guess it's not the best time to ask~"
        "Try to see it his way" if crier > 2:
            $ crier += 1
            "I stared at the saw and thought about what he said."
            p "Like...."
            "I cleared my throat."
            p "Like someone built it to cut through wood as quickly and cleanly as possible."
            p "And... nothing else."
            s loving "Heh..."
            s knowing "Very clever."
            s "But I asked you how you {i}feel{/i}."
            s question "Does it make you feel... safe?"
            p "No..."
            s unhinged "It doesn't feel good to look at it, does it?"
            jump hisway
        "???" if crier <= 2:
            pass
        "Refuse to answer":
            $ crier -= 1
            s question "Hm?"
            if strade_love > 80:
                s question "Are you staying quiet... because you're afraid to make me excited?"
                s laugh "Haha!"
                s knowing "You know me so well already~"
            else:
                s laugh "Maybe it's a bit much to ask right now, haha!"
    s neutral "Not very good though, right?"
    label hisway:
    s knowing "Even if I wasn't about to turn it on and push you into it."
    "I stiffened, and a cold bead of sweat rolled down my back."
    s "People think machines are ugly."
    s examining "More than ugly... Hmm... Repulsive."
    s knowing "People make the machines, but they don't want to look at them."
    s "I find that very interesting."
    s "But it does make some sense, doesn't it?"
    s sadistic "Intentions can be very ugly."
    play sound "audio/sfx_light.ogg"
    queue sound "audio/sfx_saw_start.ogg"
    play music saw fadeout 0.2 fadein 0.2
    show saw move
    "A click, a high pitched mechanical scream, and the saw came to life right in front of my face."
    "My body moved on its own, straining against him, desperately trying to get away from the saw." with vpunchtiny
    "His hand gripped the back of my head."
    "I pushed against the table, clinging and scraping and trying to get any kind of purchase." with vpunchtiny
    "I yelled and begged, but my voice was lost in the noise."
    "My weakened body's desperate thrashing didn't seem to affect him at all."
    show saw move:
        easein 0.2 zoom 1.2
    "The muscles in his arm pressed my face closer and closer to the spinning blade." with vpunchtiny
    "Like a concrete wall, crushing me."
    "Is he really going to just kill me like this!?"
    "I screamed and cried, but it only seemed to waste my extremely limited strength."
    "My nose was only millimeters from the machine now."
    "I couldn't spare any effort to scream anymore."
    "Only the scream of the blade filled the air now."
    "And still, he pushed."
    show saw move at pulse:
        zoom 1.3
    play music struggle
    if persistent.timermenus:
        hide screen bar_HP
        hide screen bar_sanity
        window hide
        $ renpy.choice_for_skipping()
        $ _skipping = False
        show screen struggle(5.0,1.0,"Struggle!","struggle2win","struggle2lose")
        $ renpy.pause(hard=True)
    else:
        hide screen bar_HP
        hide screen bar_sanity
        menu:
            "Keep struggling":
                label struggle2win:
                    $ _skipping = True
                    if persistent.timermenus:
                        $ renpy.pause(1.0,hard=True)
                        show screen bar_HP
                        show screen bar_sanity
                    if struggleminute == True and achievement.has("ach_tired_finger") != True:
                        $ persistent.ach_tired_finger = True
                        $ achievement.grant("ach_tired_finger")
                        $ renpy.notify("{image=diamond} Achievement Unlocked: TIRED FINGER")
                        init:
                            $ achievement.register("ach_tired_finger")
                            $ achievement.sync()
                            $ renpy.save_persistent()
                            if persistent.ach_tired_finger == True and achievement.has("ach_tired_finger") != True:
                                $ achievement.grant("ach_tired_finger")
                                $ achievement.register("ach_tired_finger")
                                $ achievement.sync()
                    play music saw fadeout 0.2 fadein 0.2
                    jump day3_sawcon
            "Give up":

                label struggle2lose:
                    $ _skipping = True
                    if persistent.timermenus:
                        $ renpy.pause(1.0,hard=True)
                        show screen bar_HP
                        show screen bar_sanity
                    if struggleminute == True and achievement.has("ach_tired_finger") != True:
                        $ persistent.ach_tired_finger = True
                        $ achievement.grant("ach_tired_finger")
                        $ renpy.notify("{image=diamond} Achievement Unlocked: TIRED FINGER")
                        init:
                            $ achievement.register("ach_tired_finger")
                            $ achievement.sync()
                            $ renpy.save_persistent()
                            if persistent.ach_tired_finger == True and achievement.has("ach_tired_finger") != True:
                                $ achievement.grant("ach_tired_finger")
                                $ achievement.register("ach_tired_finger")
                                $ achievement.sync()
                    show saw move:
                        easein 0.2 zoom 1.2
                    play music saw fadeout 0.2 fadein 0.2
                    "My last sliver of strength left my body."
                    show saw move:
                        easein 0.2 zoom 1.8
                    pause 0.2
                    scene red
                    $ stat_health -= 100
                    $ stat_sanity -= 100
                    play sound "audio/sfx_saw_head.ogg"
                    stop music fadeout 3.0
                    stop ambient
                    "Without resistance, his arm pushed my head into the saw." with vpunchhard
                    "I thought I might have heard him yell..."
                    $ deathmessage = "You got a splitting headache"
                    $ persistent.endings.add("You got a splitting headache")
                    $ persistent.deathcounter += 1
                    $ persistent.deathtokens += 1
                    $ renpy.save_persistent()
                    jump death
label day3_attack:

    "A fresh wave of pain exploded from my injuries."
    "I groaned and slid my hands across the floor, trying to get them beneath my shoulders."
    show basement:
        easeout_expo 0.1 xalign 0.0 yalign 1.0
    pause 0.1
    show basement:
        transform_anchor True
        yanchor 0.5
        xanchor 0.5
        rotate 0
        yalign 0.0
        xalign 1.0
        zoom 1.0
        easeout_expo 0.1 xalign 0.5 yalign 0.2 rotate 10
    pause 0.3
    show strade stomp with quickdissolve
    show bar_stomp_1 at bar_stomp_1_transform
    show bar_stomp_2 at bar_stomp_2_transform
    play sound "audio/sfx_clothing_short.ogg"
    "A boot pushed underneath my chest and pried my body upward, flipping me over onto my back." with hpunchtiny
    s "I can't let you make any moves like that, buddy."
    play sound "audio/sfx_shuffle.ogg"
    "His boot returned to my chest and pushed down." with vpunchtiny
    if fighter < -2 and not fighter_surprise:
        $ fighter_surprise = True
        call mercurial_checker from _call_mercurial_checker_18
        $ fighter = 0
        s stomp surprised "I'm a little surprised to see you trying to fight back!"
        s stomp smile "But I understand. You just want to live."
    else:
        s stomp smile "I know you're just trying to live."
        s "I get it."
    show strade press -smile
    "His weight shifted, and the air was forced from my lungs." with vpunchtiny
    s stomp press smile "And I admire it!"
    show strade stomp smile
    "His foot lifted just enough for a bit of air to make it into my body."
    $ stat_health -= 1
    show strade stomp press sadistic
    play sound "audio/sfx_impact_soft2.ogg" volume 0.5
    "Then it slammed back down." with vpunch
    if sanity <= 0 or health <= 0:
        jump healthsanitydeath
    show strade stomp press
    "I wheezed under his boot, weakly grasping at him."
    if strade_love >= 70:
        s "But you belong to me now."
        s "You need to behave."
    else:
        s "But I can't let you get away with it."
    $ stat_health -= 5
    show strade stomp press sadistic
    play sound "audio/sfx_impact_soft_hit.ogg"
    "He stomped on my chest, much harder than before." with vpunch
    s stomp press question "You understand, right?"
    show strade stomp press
    if meme:
        p "-Ep"
        s stomp question "Hm?"
        p "Step on me daddy."
        s stomp smile "Pff!"
        s "Do I {i}look{/i} like your daddy?"
        p "No comment."
        show strade stomp smile
        "His foot left my chest."
    else:
        "I could only writhe under him, completely unable to breathe."
        show strade stomp smile
        "His foot left my chest, but the wind was still knocked out of me."
    if strade_love >= 70:
        show strade stomp hesitate
        "He looked down at me and seemed to hesitate."
        s "I think..."
        s "Hm. I think you learned your lesson."
        s stomp question "Right?"
        "I nodded with all the energy I had left."
        if achievement.has("ach_got_away_with_it") != True:
            $ persistent.ach_got_away_with_it = True
            $ achievement.grant("ach_got_away_with_it")
            $ renpy.notify("{image=diamond} Achievement Unlocked: GOT AWAY WITH IT")
            init:
                $ achievement.register("ach_got_away_with_it")
                $ achievement.sync()
                $ renpy.save_persistent()
                if persistent.ach_got_away_with_it == True and achievement.has("ach_got_away_with_it") != True:
                    $ achievement.grant("ach_got_away_with_it")
                    $ achievement.register("ach_got_away_with_it")
                    $ achievement.sync()
        play music suspensestrade fadeout 0.2 fadein 0.2
        hide strade with quickdissolve
        hide bar_stomp_1
        hide bar_stomp_2
        pause 0.25
        show basement:
            easein 0.1 yalign 0.2 rotate 0
        play sound "audio/sfx_clothing_short.ogg" volume 0.5
        "He walked behind me and grabbed me under my arms." with hpunchtiny
        show basement:
            easeout_bounce 0.5 yalign 0.5
        "Then he pulled me to my shaking feet."
        "My aching lungs started to let air back inside in a frustrating trickle."
        if knife or unhiddenties:
            $ unhiddenties = False
            $ knife = False
            "I had no will left to fight as he pocketed what I'd hidden."
        "As I started to breathe again, he started pushing me." with vpunchtiny
        jump day3_saw
    else:
        show strade stomp
        "He looked at me for a moment."
        show basement:
            easein 0.2 xalign 0.5 yalign 0.2 rotate 15 zoom 0.9
        show strade stomp neck with quickdissolve
        show bar_stomp_1 at bar_stomp_1_transform
        show bar_stomp_2 at bar_stomp_2_transform
        play sound "audio/sfx_impact_soft.ogg"
        "Then placed his boot over my neck." with vpunchtiny
        "I struggled to get free, but the pressure was impossible to shake."
        s stomp neck2 "It {i}was{/i} fun though~"
        $ stat_health -= 20
        $ stat_sanity -= 20
        show strade stomp neck:
            yanchor 0.0
            xanchor 0.85
            yalign 0
            xalign 0.65
            easein 0.2 zoom 1.05
        show red behind strade:
            alpha 0
            linear 0.2 alpha 0.2
        show basement:
            easein 0.2 xalign 0.5 yalign 0.2 rotate 15 zoom 0.85 blur 20
        play sound "audio/sfx_shuffle.ogg"
        "Panic and adrenaline drove my limbs, clawing at his leg." with vpunchtiny
        $ stat_health -= 20
        $ stat_sanity -= 20
        show strade stomp neck:
            easein 0.2 zoom 1.1
        show red:
            linear 0.2 alpha 0.4
        show basement:
            easein 0.2 xalign 0.5 yalign 0.2 rotate 15 zoom 0.84 blur 30
        play sound "audio/sfx_impact_soft.ogg"
        "His boot kept pressing down, crushing my trachea." with vpunchtiny
        $ stat_health -= 20
        $ stat_sanity -= 20
        show strade stomp neck3:
            easein 0.2 zoom 1.15
        show red:
            linear 0.2 alpha 0.6
        show basement:
            easein 0.2 xalign 0.5 yalign 0.2 rotate 15 zoom 0.83
        play sound "audio/sfx_clothing.ogg"
        "I fought with all the desperation of a doomed animal in a wire trap." with vpunchtiny
        $ stat_health -= 20
        $ stat_sanity -= 20
        show strade stomp neck3:
            easein 0.2 zoom 1.2
        show red:
            linear 0.2 alpha 0.8
        show basement:
            easein 0.2 xalign 0.5 yalign 0.2 rotate 15 zoom 0.82
        play sound "audio/sfx_impact_soft2.ogg"
        "My arms fell to the floor, muscles completely bereft of oxygen to drive them." with vpunchtiny
        $ stat_health -= 20
        $ stat_sanity -= 20
        show strade stomp neck3:
            easein 0.2 zoom 1.25
        show red:
            linear 0.2 alpha 1.0
        show basement:
            easein 0.2 xalign 0.5 yalign 0.2 rotate 15 zoom 0.80
        "My mouth stayed open in a silent scream."
        scene red with dissolve
        play sound "audio/sfx_bone_snap2.ogg"
        "The last thing I felt was the crunch of my broken neck." with vpunchtiny
        $ deathmessage = "He left you breathless"
        $ persistent.endings.add("He left you breathless")
        $ persistent.deathcounter += 1
        $ persistent.deathtokens += 1
        $ renpy.save_persistent()
        jump death

label day3_sawcon:
    show saw move:
        easein 0.2 zoom 1.0
    "The whirring disc seemed to practically touch me."
    "Just as my strength was giving out, his iron grip softened."
    "I let myself fall to the table just beside the saw." with vpunchtiny
    s breathy "Ha... Haha..."
    "He bent over my body, pressing me into the vibrating table."
    s "I almost did it..."
    "His voice was a little hard to hear over the saw, but he spoke very close to my ear."
    s breathy2 "That would have been no fun."
    s breathy "You'd have died right there!"
    "I felt his gut bounce against me as he laughed."
    "I didn't know if it was the blithe way he spoke about killing me, or if it was the noise,"
    "But I felt lightheaded."
    if sex:
        show black zorder 2:
            alpha 0
            linear 10.0 alpha 0.5
        "Through the dizziness, I began to register something else."
        "His gut wasn't the only thing rubbing against my back."
        "I could feel him, fully hard, grinding roughly against me."
        "A fight broke out in my head."
        "Is this better or not?"
        "I clung to a frantic hope."
        "{i}'Maybe he'll forget about the saw.'{/i}"
        "So, when he pulled down my underwear and unzipped his pants, I didn't fight it."
        "Fingers slicked with what I could only assume was spit played around my entrance."
        "For a moment I was surprised he'd bothered to prepare me in any way at all-"
        "But my surprise was short lived."
        play sound "audio/sfx_impact_soft.ogg"
        "Only seconds later, his thick shaft replaced his fingers and was roughly forced inside." with vpunchtiny
        "I cried out weakly, but the sound was drowned out in the roar of the saw."
        "He didn't waste any time warming up."
        play sound "audio/sfx_impact_soft2.ogg"
        "He immediately pulled out and slammed back in, causing my whole body to bounce on the table." with vpunch
        "The pain was intense, but my fear of the saw blade still remained at the front of my mind."
        "He launched into a brutal pace and fucked me over the table."
        "Each thrust slammed my hips bruisingly against the side."
        "I heard a moan above me- it must have been loud to get through the noise."
        if lover > 4:
            "Despite all the noise and pain, something deep inside me responded to it."
            "I couldn't help but turn my attention to his body slamming against mine."
            "To his cock, pumping inside me."
        "My shaking legs struggled to find some stability."
        "But it was futile."
        "I was completely at his mercy."
        "Without slowing his pace at all, his hands began to wander over my back."
        "One sweaty palm moved slowly down the length of my arm."
        "Until it reached my wrist."
        play sound "audio/sfx_impact_soft.ogg"
        "His thrusting repeatedly jerked my body forward." with vpunchtiny
        show black:
            linear 0.2 alpha 0.0
        show sawhands:
            yalign 0.5
            xalign 0.5
            zoom 1.5
            yoffset 720
            easein 0.2 yoffset 100 zoom 0.9
        pause 0.2
        "His hand closed around my wrist and pushed it over the top of the table." with vpunchtiny
        "Grinding, slowly over the surface."
        show sawhands:
            easein 0.1 yoffset 110 xoffset -20 zoom 0.85
        pause 0.1
        "Every slam, deep inside my sensitive core, pushed my wrist a little further forward." with vpunchtiny
        "With a new rush of panic, I saw his guiding path."
        show sawhands:
            easein 0.1 yoffset 115 xoffset -25 zoom 0.8
        pause 0.1
        "My imprisoned hand was being forced closer and closer to the spinning blade."
        if lover > 4:
            "I knew what he was doing, but I still couldn't focus."
            "I could feel every bit of his cock, and I wanted more."
            "I tried to position myself better, to take him deeper."
            "He definitely noticed."
            play sound "audio/sfx_impact_soft.ogg"
            "He took advantage and pushed inside with an animalistic groan." with vpunchtiny
            "It felt like a surge of lightning."
        else:
            "I tried to beg and scream, but it was lost in the noise."
            "I squirmed, pitifully writhing with my depleted energy."
            "This, he noticed."
            play sound "audio/sfx_impact_soft.ogg"
            "But he only responded with an animalistic groan and a faster pace." with vpunchtiny
        "My body stretched painfully as he seemed to get harder."
        if lover > 4:
            "I was being pushed over the edge."
            "A climax like nothing I ever felt seemed to crush my abused body."
            "I cried out again, this time in needy pleasure."
            show sawhands:
                easein 0.1 yoffset 125 xoffset -25 zoom 0.75
            pause 0.1
            "I hardly noticed as my fingers approached the saw."
        else:
            hide sawhands
            show sawhands2 at spriteshake:
                zoom 0.9
                xoffset 50
                yoffset 80
            "My terror exploded as my fingers approached the saw."
        $ stat_sanity -= 10
        $ stat_health -= 5
        show black:
            alpha 1.0
        show effect_bloodsplatter onlayer transient:
            xalign 0.5
            yalign 0.5
            zoom 1.5
        pause 0.1
        show effect_bloodsplatter_thick onlayer transient:
            xalign 0.5
            yalign 0.5
            zoom 1.5
        play sound "audio/sfx_saw_cut.ogg"
        stop music fadeout 0.2
        "Then, in one motion, he pushed my hand into the saw, severing my ring and pinkie fingers." with vpunch
        "I froze in shock as he slammed into me one last time, pumping cum as deep as possible." with vpunch
    else:
        show black zorder 2:
            alpha 0
            linear 10.0 alpha 0.5
        "I expected him to turn the saw off, or release me."
        "But instead, he leaned over my body."
        "The pressure of his weight squashed me against the table."
        "His hand grabbed my head again, but pressed down." with vpunchtiny
        "My face was trapped between his grip and cold metal."
        "My shaking legs struggled to find some stability."
        "But it was futile."
        "I was completely at his mercy."
        "His free hand began to wander over my back."
        "The sweaty palm moved to my shoulder, then down the length of my arm."
        "Until it reached my wrist."
        "His voice rumbled above me, barely audible against the noise."
        s breathy2 "Let's do something else, instead."
        show black:
            linear 0.2 alpha 0.0
        show sawhands:
            yalign 0.5
            xalign 0.5
            zoom 1.5
            yoffset 720
            easein 0.2 yoffset 100 zoom 0.9
        pause 0.2
        "His hand closed around my wrist and pushed it over the top of the table." with vpunchtiny
        "Grinding, slowly over the surface."
        "With a new rush of panic, I saw his guiding path."
        show sawhands:
            easein 0.1 yoffset 110 xoffset -20 zoom 0.85
        pause 0.1
        "My imprisoned hand was being forced closer and closer to the spinning blade."
        show sawhands:
            easein 0.1 yoffset 115 xoffset -25 zoom 0.8
        pause 0.1
        "I tried to beg and scream, but it was lost in the noise."
        "I squirmed, pitifully writhing with my depleted energy." with vpunchtiny
        "This, he noticed."
        "But he only responded with a laugh I felt rather than heard." with vpunchtiny
        hide sawhands
        show sawhands2 at spriteshake:
            zoom 0.9
            xoffset 50
            yoffset 80
        "My terror exploded as my fingers approached the saw."
        $ stat_sanity -= 10
        $ stat_health -= 5
        show black:
            alpha 1.0
        show effect_bloodsplatter onlayer transient:
            xalign 0.5
            yalign 0.5
            zoom 1.5
        pause 0.1
        show effect_bloodsplatter_thick onlayer transient:
            xalign 0.5
            yalign 0.5
            zoom 1.5
        play sound "audio/sfx_saw_cut.ogg"
        stop music fadeout 0.2
        "Then, in one motion, he pushed my hand into the saw, severing my ring and pinkie fingers." with vpunch
        "I froze in shock as I watched my hand withdraw, now short of two fingers."
    hide sawhands
    hide sawhands2
    show black:
        linear 2 alpha 0
    show saw bloody:
        zoom 1.5
        easein 0.5 zoom 1.0
    pause 0.2
    show sawhands3 behind black:
        xalign 0.5
        yalign 1.0
        zoom 0.8
        yoffset 720
        easein_expo 1.0 zoom 1.0 yoffset 0
    play sound "audio/sfx_saw_stop.ogg"
    play music suspense fadein 0.5
    "The saw finally stopped, but my ears were still ringing."
    show black behind sawhands3:
        linear 5 alpha 0.5
    "I kept looking at the stumps on my hand."
    "Is this someone else's hand?"
    show black:
        linear 0.5 alpha 1
    show sawhands3 behind black:
        easeout 0.5 yoffset 720 alpha 0
    "I was only vaguely aware of motions as he dragged my limp body back to the pole."
    "A trail of blood followed me."
    "It's my hand. It's my hand."
    "It's my..."
    "Dots connected. Nerves fired. Pain finally found its way into my brain."
    "It took only moments to progress from warmth to excruciating torment."
    "Yet somehow, I felt a strange sense of relief."
    "Pain was familiar. It was something I understood."
    "I didn't even scream, I didn't have it in me."
    hide sawhands3
    hide saw
    show strade close2 interested hairdown behind black:
        yalign 1.0
        easein 0.5 yalign 0.0
    show black:
        linear 0.5 alpha 0
    show basement:
        yalign 0.6
        easein 0.5 yalign 0.4
    camera:
        blur 50
        linear 3 blur 0
    s "Can you hear me?"
    "I looked up at him. The source of pain."
    s close2 chill hairdown "You look like you're in shock~"
    "I heard his words but my mind wasn't forming a reply."
    show strade close2 concentrating hairdown:
        easein 0.5 yalign 1.0
    show basement:
        easein 0.5 yalign 0.6
    "My gaze dragged over his body."
    hide black
    if sanity <= 0 or health <= 0:
        jump healthsanitydeath
    "Medkit."
    "That means it's over."
    show strade close2 concentrating hairdown:
        easein 0.2 yalign 0.0
    show basement:
        easein 0.2 yalign 0.4
    pause 0.2
    show strade close2 fingerlick1 with quickdissolve
    play music torture3 fadeout 0.2 fadein 0.2
    "Acid lightning shot through my arm as he picked it up and held my hand."
    "Tears were flowing down my face."
    camera:
        linear 0.2 blur 30
        linear 1.0 blur 0
    "When did that start?"
    "He held the bleeding remains of my hand as if he was about to ask me to a dance."
    "A dry husk of a laugh escaped my mouth." with vpunchtiny
    "The image was funny."
    s close2 fingerlick2 "Ohhh~"
    s close2 fingerlick3 "Have I broken you?"
    "Break... I rolled the word in my mind but couldn't find its meaning."
    show strade close2 fingerlick4 with quickdissolve
    "Meanwhile, he raised my fingers to his lips."
    camera:
        linear 0.2 blur 30
        linear 1.0 blur 0
    "He ran his tongue over my index finger, lapping at the blood that coated it."
    "I shivered as a jolt of pain pulsed through my arm."
    "Even my undamaged fingers hurt..."
    "The agony spread like radiation."
    show strade close2 fingerlick5 with quickdissolve
    "I twitched in surprise as he pulled both my remaining fingers into his mouth."
    if sex:
        "The radial pain wasn't enough to distract me from the feeling of his tongue."
        "The hot, wet muscle slipped between and around my fingers."
        if lover > 4:
            "I felt my neck heating up."
            "The warm softness of his mouth was pulling me in."
            "He'd never been anything but hard before."
            "My head couldn't make sense of it, but something deep in my body could."
            "I gulped, trying to ignore it."
            "But as usual, he could tell."
            show strade close2 fingerlick6
            "He ran his tongue along me again, and I felt every texture in his mouth."
            "He let my fingers slide out and breathed hot and heavy over my hand."
            show black behind strade:
                alpha 0
                linear 2.0 alpha 0.5
            show strade close2 fingerlick7 with quickdissolve
            s "I felt you cum, you know."
            "This time, his words made total sense, but I wished they hadn't."
            "My face flushed red."
            s close2 fingerlick8 "You liked being fucked on a tablesaw, didn't you?"
            p "I- No, I-"
            s close2 fingerlick9 "Bahaha!"
            s close2 fingerlick7 "You can lie all you want, but your body tells the truth."
            show strade close2 fingerlick10 with quickdissolve
            "He ran his tongue over my fingers again, as if proving a point."
            s "Even when you're all torn up and bloody..."
            s "You still wanted me to push you down and bend you over..."
            s "And fuck you. Hard."
            "I couldn't breathe."
            "Part of me wished he'd just sawed my head instead."
            show strade close2 fingerlick7 with quickdissolve
            s "{nw}"
            $ stat_love += 10
            s "Fascinating~"
            show black behind strade:
                linear 2.0 alpha 0.0
            if strade_love >= 100:
                jump lovedeath
            jump day3_cleanup
        else:
            "I felt my neck heating up."
            "The warm softness of his mouth was pulling me in."
            "He'd never been anything but hard before."
            "I couldn't make sense of it."
            show strade close2 fingerlick6
            "He ran his tongue along me again, and I felt every texture in his mouth."
            "He let my fingers slide out and breathed hot and heavy over my hand."
            show strade close2 panting hairdown with quickdissolve
            "I sat in stunned silence as he finally stopped."
            "My addled mind wondered if the shameless display I just witnessed really happened."
            show strade close2 chill hairdown
            s "I couldn't help myself..."

            s "You make me... ah... what's the English word for 'verklempt'?"
            "I shuddered at the feeling of his spit cooling on me, barely hearing him."
            jump day3_cleanup
    else:
        "The radial pain wasn't enough to distract me from the unsettling feeling of his tongue."
        "I squirmed in place, too weak to escape him, but too alert to ignore it."
        "The texture of his tongue running over my fingers made my stomach flip."
        show strade close2 chill hairdown with quickdissolve
        "He finally pulled my fingers out, now clean of blood."
        s "I couldn't help myself..."
        if lover > 4:
            s "{nw}"
            $ stat_love += 10
            s close2 panting hairdown "And it looked like you got a bit excited too."
            if strade_love >= 100:
                jump lovedeath

        s "You make me... ah... what's the English word for 'verklempt'?"
        "I shuddered at the feeling of his spit cooling on me, barely hearing him."
        jump day3_cleanup
label day3_cleanup:
    show strade close2 pushback with quickdissolve
    s "Well,"
    show strade close2 chillsmirk with quickdissolve
    play music suspense fadeout 0.2 fadein 0.2
    s "I'd better get you cleaned up."
    camera:
        linear 0.2 blur 30
        linear 1.0 blur 0
    hide black
    "My rapidly weakening body wavered against the pole."
    s close2 chill "But first..."
    s close2 chillsmirk "Hah..."
    show strade close2 lookdown
    "He absentmindedly rubbed the fingers on his left hand slowly before continuing."
    s close2 chillsmirk "I have to know more."
    s close2 interested "Tell me- how does your hand feel?"
    show strade close2 chillsmirk
    if fighter > 4:
        "I wanted to scream or lunge at him."
        "My limbs shook as I tried to move."
        "But I couldn't do much more than groan miserably at him."
    elif crier > 3:
        "Tears rolled down my cheeks."
        "I tried to answer him, but the sight of my mutilated hand seemed to choke me."
        "Only a broken, weak sob escaped me."
    elif lover > 3:
        "I wanted to answer him."
        "I wanted to... make him happy with me."
        "But I could barely move or speak."
        "A desperate moan was all I could get out."
    else:
        "I could hardly understand what he was saying, let alone say anything back."
        "I grunted softly in reply."
    s close2 chillsmirk "Is that all you can manage..?"
    s close2 granola give "Come on..." with quickdissolve
    show strade close2 granola give2
    if meme:
        play sound "audio/sfx_meme_squeeze.ogg"
    "He squeezed my cheek, as if he could force words from me like a toy."
    s close2 touch blush "Give me more."
    camera:
        linear 0.2 blur 30
        linear 1.0 blur 0
    "He gripped my chin and waited for me to speak."
    if fighter > 4:
        "I used the last shred of my energy to try and escape his hands." with hpunchtiny
        "But I could barely even stay conscious."
        show strade close2 touch blush2
        "I struggled to keep my eyes open as I stared angrily at him."
    elif crier > 3:
        "I could tell it wasn't about my reply anymore."
        "He was hungrily soaking me up."
        "Everything about me."
        show strade close2 touch blush2
        "I looked in his eyes and endured the humiliation."
    elif lover > 3:
        "I had no energy to do anything anymore."
        "I let myself relax into his touch."
        show strade close2 touch blush2
        "There wasn't a shred of fight left in me and he knew it."
    else:
        "I had nothing more to give him."
        "I stared dully at him, ready for whatever horror awaited me next."
    show strade close2 relaxed with quickdissolve
    s "..."
    "{nw}"
    show strade close2 knowing with quickdissolve
    s "Alright."
    if meme:
        p "Can I have the fingers?"
        s close2 question "Hm?"
        p "I want the..."
        p "The fingers."
        s "The ones I cut off?"
        p "Yah."
        s close2 laugh "Haha!"
        s close2 knowing "Sorry, but I need them."
        s close2 chillsmirk "I'm gonna prank Ren."
        p "Aw-"
    s close2 knowing "Let's finish this."
    "{nw}"
    show strade close2 alcohol1 with quickdissolve
    "He held up my hand again, along with a bottle."
    show strade close2 alcohol2
    "I recognized it only a split second before the alcohol poured over my stumps."
    camera:
        linear 0.2 blur 30
        linear 1.0 blur 0
    scene red with eyedissolve_close
    scene black with quickdissolve
    $ stat_sanity -= 5
    "Searing pain became a tear in my reality, a dark void that swallowed me."
    stop music fadeout 0.5
    stop ambient fadeout 0.5
    show pitchblack onlayer screens zorder 200 with quickdissolve
    pause 2.0
    hide pitchblack onlayer screens with quickdissolve
    scene basement dark with eyedissolve_open
    $ save_name = "Night Three - " + player_name
    $ bound = True
    play ambient basement fadein 0.2
    play music basementmusic fadein 0.2
    "I gasped and coughed."
    show basement dark:
        easein 0.25 xalign 0.0
        pause 0.5
        easeout 0.25 xalign 0.5
        easein 0.25 xalign 1.0
        pause 0.5
        easeout 0.25 xalign 0.5
    "Then I looked around frantically, trying to figure out where he went."
    "I froze as I registered a strange noise."
    "... Snoring?"
    "I remembered my hand."
    "I inhaled sharply at the surge of pain as I tried to pull it in front of me."
    "A tiny whimper escaped my lips."
    "I'm bound to the pole again."
    "I gingerly felt around my injured hand with my good one."
    "I felt cloth... bandages."
    "I prodded at the stumps despite the pain."
    "My insides seemed to flip."
    "My fingers were missing... but it felt like they were still there."
    "I remembered the scream of the saw and shook the thought from my mind." with hpunch
    "I need to concentrate and get my bearings."
    "I felt the stumps more carefully."
    "They were rounded... a suggestion of stitches closing them up."
    "But I couldn't be sure."
    "My attention returned to the snoring."
    show basement dark:
        easein 0.4 xalign 1.0
    "It seemed to be coming from the door to my right."
    "My brow furrowed in concentration."
    "Did I pass out before?"
    "How long has it been?"
    "I felt like I could think again... but my body was a mess."
    show basement dark:
        easein 0.4 xalign 0.5
    "I was tired too."
    show basement dark:
        easein 0.6 yalign 0.6
    "Very tired."
label night3:
    $ nightsearch_stairs = True
    $ nightsearch_door = True
    hide screen bar_HP
    hide screen bar_sanity
    window hide
    $ renpy.choice_for_skipping()
    $ _skipping = False
    show pitchblack
    show basement dark onlayer farback
    show screen basement_rest(night=3)
    show screen basement_struggle(struggleattempt=0, night=3)
    show screen basement_search(night=3)
    $ renpy.pause(hard=True)
label night3_poststruggle:
    hide screen bar_HP
    hide screen bar_sanity
    window hide
    $ renpy.choice_for_skipping()
    $ _skipping = False
    show pitchblack
    show basement dark onlayer farback
    show screen basement_rest(night=3)
    show screen basement_search(night=3)
    $ renpy.pause(hard=True)
label night3_rest:
    $ _skipping = True
    hide pitchblack
    hide basement dark onlayer farback
    show basement dark:
        yalign 0.9
        easein 0.5 yalign 0.5
    if bound:
        scene black with eyedissolve_close
        "I leaned back and closed my eyes."
        "I didn't have to wait long for the void to pull me under again."
    else:
        "I looked at the split tape near the pole on the floor."
        "Well. I can’t fix that."
        show basement dark:
            easein 0.5 yalign 0.9
        "I curled up on the cold hard ground."
        scene black with eyedissolve_close
        "The rhythmic snoring began to quiet my mind."
        "I let myself go numb."
        "And eventually, I fell asleep."
    $ stat_health += 10
    $ stat_sanity += 30
    stop music fadeout 0.5
    stop ambient fadeout 0.5
    show pitchblack onlayer screens zorder 200 with quickdissolve
    pause 2.0
    hide pitchblack onlayer screens with quickdissolve
    jump day4
label night3_strugglegiveup:
    $ _skipping = True
    hide pitchblack
    hide basement dark onlayer farback
    show basement dark:
        yalign 0.2
        easein_bounce 0.5 yalign 0.5
    pause 0.5
    show screen bar_sanity
    pause 0.5
    $ stat_sanity -= 5
    p "Ahn!"
    hide screen bar_sanity
    if sanity <= 30:
        p "My fingers... my fingers, my fingers.... my..."
        "A strange, nervous laugh fell out of my mouth."
    else:
        "My hand hurt way too much to struggle."
        "I'm definitely not getting out of the tape like this..."
    jump night3_poststruggle
label night3_search_grate:
    $ _skipping = True
    hide pitchblack
    hide screen basement_struggle
    hide basement dark onlayer farback
    show basement dark:
        xalign 0.5
        yalign 0.8
        easein 0.5 xalign 0.5 yalign 1.0
    "I looked at the drain on the floor."
    "I stretched my foot out and tried to push the grate off."
    show opendrain
    play sound "audio/sfx_grate_open.ogg"
    "It took several tries, but eventually I was able to push the grate aside."
    if hiddenknife:
        $ hiddenknife = False
        $ knife = True
        "I felt around with my toes in the dark drain."
        "The only thing I could reach was the hilt of the knife."
        "I bit my lip and pushed it against the edge of the drain."
        "I used all of my will to prevent myself from shaking as the knife slowly emerged from the drain."
        play sound "audio/sfx_knife_drop.ogg" volume 0.25
        "With a small clatter and my heart pounding in my ears- the knife slid out onto the floor."
        p "Okay... Okay!"
        "It's out, I just need to get it over to my hands."
        "I pulled the knife towards my thighs easily."
        "I breathed and took a moment to bask in my partial success."
        play sound "audio/sfx_shuffle.ogg"
        "Then I started shuffling, moving my butt to try to get the knife closer to the pole." with hpunchtiny
        "I started aching and sweating, but I wasn't about to give up."
        "Bit by bit, the knife got closer to my hands."
        "Until finally, with a rush of excitement, my fingers grazed the side of the blade."
        play sound "audio/sfx_tape_pull.ogg"
        "I quickly shuffled and grasped the knife, then held it against my tape." with hpunchtiny
        "It was clumsy, and my skin didn't escape totally wound-free,"
        play sound "audio/sfx_tape_free.ogg"
        "But eventually the tape was severed." with vpunchtiny
        "I pulled my wounded hand in close to my chest."
        "Seeing my two finger stumps wrapped in clean bandages tempered my excitement."
        "But I knew I had work to do."
        show basement dark:
            easeout_bounce 1.5 xalign 0.5 yalign 0.5
        show opendrain:
            easeout_bounce 1.5 yoffset 700
        "So with some effort, I shakily stood up."
        $ bound = False
        if hiddenties:
            $ hiddenties = False
            $ unhiddenties = True
            "I crossed the floor to the drain and pulled out the zip ties I hid earlier as well."
            "These might come in handy..."
        else:
            "I crossed the floor over to the drain."
        hide opendrain
        play sound "audio/sfx_grate_close.ogg"
        "Then, I pushed the grate back over."
        if talker > 4:
            if fighter > 3:
                p "Time for some {i}payback{/i}, I think."
            else:
                p "I have to make these count..."
        jump night3_search
    else:
        "I tried to dip my toes inside the drain, but nothing stuck out enough for me to grab it."
        "How did Ren ever get that bottle out of there!?"
        if crier > 1:
            "I tried to bite back tears and failed."
            p "Fuck..."
        elif fighter > 3:
            play sound "audio/sfx_impact_soft_hit.ogg"
            "I slammed my heel down near the drain in frustration." with vpunchtiny
            "I winced and groaned, immediately regretting it."
        else:
            "I huffed in annoyance and let myself slump forward in defeat."
        "I don't know what I expected to do with my arms tied like this anyway."
        hide opendrain
        play sound "audio/sfx_grate_close.ogg"
        "I pushed the grate back over the top of the drain."
        "I guess rest is my only option."
        jump night3_rest
label night3_search:
    hide screen bar_HP
    hide screen bar_sanity
    window hide
    $ renpy.choice_for_skipping()
    $ _skipping = False
    show pitchblack
    show basement dark onlayer farback
    show screen basement_rest(night=3)
    show screen basement_search(night=33)
    $ renpy.pause(hard=True)
label night3_search_leave:
    $ _skipping = True
    hide pitchblack
    $ nightsearch_stairs = False
    hide basement dark onlayer farback
    show basement dark:
        xalign 0.25
        yalign 0.5
        easein 0.5 xalign 0.1 yalign 0.4
    "I headed towards the dark staircase."
    "My legs were still tender, but I was able to limp forward well enough."
    "I placed my foot on the first stair carefully."
    "Then, with a little more courage, I began to climb."
    play sound "audio/sfx_stair_creak.ogg"
    "A creak in the wood instantly froze my body."
    "I waited in the dark, half expecting my world to end."
    "But a long snore from the other side of the basement reassured me."
    "I’m still safe- for now."
    "I kept climbing, so slowly and carefully I could swear half an hour passed."
    show basementdoor with quickdissolve
    "Then, I reached the heavy door."
    "Another snore told me in no uncertain terms- he wasn’t on the other side."
    play sound "audio/sfx_door_rattle.ogg"
    "I twisted the handle and pushed."
    "Then my heart sank."
    "It’s locked... it’s locked from the other side."
    "I twisted the knob and tested the door every way I could- but it was no use."
    "There was the lock on my side, but I didn’t see how that would do me any good."
    "I pushed my rising panic back down."
    "I have to do something..."
    hide screen bar_HP
    hide screen bar_sanity
    menu:
        "Go back downstairs":
            "I let out a silent sigh of defeat."
            "This isn’t going to work."
            hide basementdoor with quickdissolve
            "I slowly and carefully descended the staircase, taking care to avoid creaks."
            "At least I tried, right?"
            "The reassurance felt empty."
            show basement dark:
                easein 0.5 xalign 0.5 yalign 0.5
            "As my feet touched familiar concrete, my spirit seemed to crumble."
            $ stat_sanity -= 10
            "I’m going to die here... aren’t I?"
            if sanity <= 0:
                show basement dark:
                    easein_expo 0.5 xalign 0.5 yalign 1.0
                pause 0.5
                "I crumpled to the floor." with vpunchtiny
                scene black with eyedissolve_close
                "I can't take it any more."
                "I can't."
                "I curled into a ball."
                "I didn't know when I fell asleep."
                stop music fadeout 0.5
                stop ambient fadeout 0.5
                show pitchblack onlayer screens zorder 200 with quickdissolve
                pause 2.0
                $ stat_sanity += 10
                hide pitchblack onlayer screens with quickdissolve
                jump day4
            else:
                "I shook my head."
                "Even despair has no point anymore."
                jump night3_search
        "Lock the door on this side":
            $ night3_doorlock = True
            pause 0.5
            show basementdoor locked
            play sound "audio/sfx_door_lock.ogg"
            "I grasped the sliding lock and pulled it carefully into place." with hpunchtiny
            if meme:
                p "No Rens allowed! :3"
                hide basementdoor with quickdissolve
                "I slowly descended back down the staircase, carefully avoiding the creaky spots."
            else:
                "I knew Strade was sleeping down here, but for some reason it made me feel a little better."
                "Like I had some tiny bit of control."
                "I nodded at the door, greedily accepting my tiny symbol of agency."
                hide basementdoor with quickdissolve
                "Then I slowly descended back down the staircase, carefully avoiding the creaky spots."
            "Once my foot touched concrete, the familiar despair crept back in."
            show basement dark:
                easein 0.5 xalign 0.5 yalign 0.5
            "I made my way over to the metal pole."
            "It was a symbol of death and suffering. Unimaginable cruelty."
            "I reached out and touched it."
            "But it was just a pole."
            "Just metal. Just an object. Just silence."
            "I leaned against it and sighed."
            jump night3_search
        "Knock on the door for help":
            "I have to risk it."
            play sound "audio/sfx_door_knock1.ogg"
            "I tapped on the door. Gingerly at first."
            p "Ren..?"
            "I was practically hissing into the door crack."
            "Nothing. Nothing but the ever-present snoring."
            play sound "audio/sfx_door_knock2.ogg"
            "I knocked again. Louder." with vpunchtiny
            p "Ren! Please..."
            "I pressed my ear against the door and waited for a reply."
            "All I could hear was my own blood pounding in my ears."
            p "REN!!!"
            play sound "audio/sfx_door_knock3.ogg"
            "I banged on the door. Desperation guiding my muscles and lacing through my voice." with vpunch
            if ren_love > 3:
                r "{color=#888888}[player_name], stop!{/color}"
                "I froze, hearing his muffled voice on the other side."
                p "Ren, {i}PLEASE!{/i}"
                r miserable "{color=#888888}I can't help you... Just go back down the stairs...{/color}"
            else:
                p "REN!!!"
                "My voice echoed through the basement."
            "My blood ran cold."
            "The snoring stopped."
            play sound "audio/sfx_door_open.ogg" volume 0.25
            "The click of a door below became footsteps."
            "I was out of options now."
            play sound "audio/sfx_door_knock4.ogg"
            "I slammed on the door, even with my mangled hand." with vpunchhard
            if ren_love > 3:
                p "REN! {b}REN!!!{/b}"
            else:
                p "REN!!! HE’S GONNA KILL ME!"
            play sound "audio/sfx_stair_creak.ogg"
            "A creak on the stairs behind me."
            p "PLEASE! GOD PLEASE JUST OPEN THE DOOR!!!" with vpunchhard
            "Slow and steady thumping."
            "I screamed wordlessly at the door, at Ren."
            play sound "audio/sfx_impact_soft.ogg"
            play music suspensenight fadeout 0.2 fadein 0.2
            "And heavy hands landed on my shoulders." with vpunchtiny
            hide basementdoor with quickdissolve
            if fighter > 2:
                "I cursed and fought as I was dragged back down the stairs."
            else:
                "I wailed as I was dragged back down the stairs."
            "I screamed for what this meant, the careless bruising of my battered body barely registering."
            "He pulled me back down into the dark."
            "Into the nightmare."
            show basement dark:
                easein 0.25 xalign 0.5 yalign 0.5
                easein_bounce 0.25 yalign 0.8
            "And deposited me into that same damned spot."
            "Right next to that fucking pole."
            jump combustion
label night3_search_door:
    $ _skipping = True
    hide pitchblack
    $ nightsearch_door = False
    hide basement dark onlayer farback
    show basement dark:
        xalign 0.8
        yalign 0.55
        easein 0.5 xalign 1.0 yalign 0.7
    "I approached the door on my right."
    show basement dark:
        xalign 1.0
        yalign 0.7
    "Another long snore emerged from within."
    "He's definitely in there."
    "I gingerly touched the knob."
    "I have to do this."
    show closeddoor
    play sound "audio/sfx_door_rattle.ogg"
    "I twisted-"
    hide closeddoor
    "But it was locked."
    if latchdiscovered:
        "My jaw clenched in frustration for a moment-"
        "But then I remembered."
        "The latch on the inside..."
        "I took a deep breath and slipped the blade of my knife in the crack of the door."
        "Then I lifted, slowly, carefully."
        play sound "audio/sfx_door_lock.ogg" volume 0.3
        "I felt the resistance of the latch and pushed it upwards."
        "Then, once I was sure it was out of the lock, I twisted the knob and pulled."
        play sound "audio/sfx_sidedoor_open.ogg"
        show opendoor
        "The door opened."
        scene mancave dark sleeper with dissolve
        "And there he was."
        show strade couch sleep with quickdissolve
        "Fast asleep on the couch."
        "I stalked, silent as the grave, and stopped next to the couch."
        "Hovering over his sleeping form."
        if meme:
            s "Ngh..."
            s "I just bought ground beef..."
            "Is he... talking in his sleep?"
            s "Ren, c'mon..."
            s "You always do this."
            s "You can hit it if you leave the damn... beef alone..."
            "Maybe I should put him out of his misery."
        if unhiddenties:
            hide screen bar_HP
            hide screen bar_sanity
            menu:
                "Use zip ties":
                    "His wrists are right here..."
                    "I looked at the ties I was carrying, suddenly as precious as diamonds."
                    "I just have to be fast..."
                    "Then he won't be able to do anything."
                    "I mentally made a map of the quickest way to do it."
                    "I didn't want to move. I was scared to touch him."
                    "Another snore sent me the message I needed to hear."
                    "{i}'This opportunity won't last.'{/i}"
                    "I forced my body into action."
                    "I grabbed his wrists and held them together."
                    "I slipped a tie under his wrists and pushed the end through the hole with desperate precision."
                    "I pulled it tight, and his body jerked." with vpunchtiny
                    "I quickly wrapped another one around his wrists and pulled it tight while he was still waking up."
                    show strade couch zipties1 with quickdissolve
                    play music reversal1 fadeout 0.2 fadein 0.2
                    s "Ughn!?"
                    play sound "audio/sfx_tape_pull.ogg"
                    "He immediately tried to pull his wrists apart."
                    show strade couch zipties2
                    s "Wh- FUCK!" with vpunch
                    s "STOP!"
                    s couch zipties3 "No, no no nonono-"
                    "His whole body suddenly thrashed."
                    s couch zipties4 "{size=30}ICH BRING DICH UM! FICK- I'LL FUCKING KILL YOU!!!{/size}" with vpunch
                    show strade couch zipties4:
                        truecenter
                        easein 0.05 zoom 1.2
                    pause 0.05
                    show strade couch zipties knife1:
                        zoom 1.0
                    with vpunchtiny
                    "I brandished the knife and held it to his throat."
                    "He recognized my threat, yet he still twitched, slicing himself slightly on the blade."
                    "I looked down to check if my ties still held strong-"
                    "And I saw blood."
                    "He'd pulled so hard he cut himself on the plastic."
                    s couch zipties knife2 "OKAY!"
                    s "Okay... Just- I will let you go!"
                    s "Cut the ties and I'll let you go!"
                    "His voice wavered."
                    "I expected him to be scared, but this was different."
                    show strade couch zipties knife1
                    "He kept jerking and twisting, as if the ties were burning him."
                    show strade couch zipties knife3
                    "He suddenly arched his back and yelled like an animal." with hpunchtiny
                    s "I'LL LET YOU GO!"
                    show strade couch zipties knife1
                    "I jabbed the knife back up to his neck." with vpunchtiny
                    p "Shut UP for a second!"
                    "He was shaking and sweating."
                    show strade couch zipties knife2
                    p "What... you can't handle a little taste of your own medicine?"
                    "I flicked the knife under his chin, but he barely paid it any attention."
                    show strade couch zipties knife1
                    "It was the ties that seemed to bother him."
                    "An incredulous scoff escaped me."
                    p "You can't take {i}being tied up{/i}."
                    show strade couch zipties knife4
                    "He clenched his jaw and his muscles jumped, injuring himself again on his bonds." with vpunchtiny
                    "It was as clear as a confession to me."
                    "He never was very good at hiding his feelings."
                    "I couldn't help but laugh. It was a strained sound."
                    p "I can't believe it."
                    label torturequestion:
                    hide screen bar_HP
                    hide screen bar_sanity
                    menu:
                        "???" if fighter <= 3 and sanity >= 35:
                            pass
                        "Torture him" if (fighter > 3 or sanity < 35):
                            show strade couch zipties torture1 with quickdissolve
                            "I raked the blade of the knife up his face, watching his reaction."
                            "He didn't scream or cry, but he definitely shook and breathed harder."
                            p "How many people did you do this to, I wonder?"
                            "He clenched his jaw, then answered."
                            show strade couch zipties torture2 with quickdissolve
                            s "Plenty."
                            p "So, you know you deserve this."
                            show strade couch zipties torture3
                            "This time it was him laughing, but it wasn't a laugh I'd heard before."
                            "It was dry and bitter."
                            s "Sure, if you believe in 'deserving'."
                            show strade couch zipties torture4:
                                truecenter
                                easein 0.05 zoom 1.2
                                easeout 0.1 zoom 1.0
                            play music reversal2 fadeout 0.2 fadein 0.2
                            play sound "audio/sfx_knife_stab.ogg"
                            if achievement.has("ach_your_turn") != True:
                                $ persistent.ach_your_turn = True
                                $ achievement.grant("ach_your_turn")
                                $ renpy.notify("{image=diamond} Achievement Unlocked: YOUR TURN")
                                init:
                                    $ achievement.register("ach_your_turn")
                                    $ achievement.sync()
                                    $ renpy.save_persistent()
                                    if persistent.ach_your_turn == True and achievement.has("ach_your_turn") != True:
                                        $ achievement.grant("ach_your_turn")
                                        $ achievement.register("ach_your_turn")
                                        $ achievement.sync()
                            "I slammed the knife through his bicep." with vpunch
                            "This time he screamed, and I relished it."
                            show strade couch zipties torture5
                            "I watched his body sweat and his wrists tug again and again against the sharp plastic."
                            "I kept my grip on the knife."
                            hide screen bar_HP
                            hide screen bar_sanity
                            menu:
                                "Twist the knife":
                                    p "Oh, I do."
                                    p "And you definitely deserve this."
                                    show strade couch zipties torture twist
                                    play sound "audio/sfx_gore_wet.ogg"
                                    "I twisted the knife in his flesh and watched him scream again." with vpunchtiny
                                    show strade couch zipties torture twist2
                                    "This time his cry ended in a pained, shuddering groan."
                                "Ask him what he meant":
                                    p "The fuck are you talking about?"
                                    show strade couch zipties torture justice1
                                    s "Ha... huh?"
                                    p "Believing in deserving."
                                    show strade couch zipties torture justice2
                                    s "Oh, ha..."
                                    s "'Deserving' is made up."
                                    s "People say 'deserving' and 'karma'... 'justice'..."
                                    s "It's all imaginary."
                                    show strade couch zipties torture justice3
                                    "I moved the knife slightly and watched him groan in pain." with hpunchtiny
                                    "But it didn't stop him from continuing."
                                    show strade couch zipties torture justice4
                                    s "People want things to be fair so badly-"
                                    s "But it's just random chaos."
                                    s "Justice isn't real."
                                    p "Is that so?"
                                    show strade couch zipties torture twist
                                    play sound "audio/sfx_gore_wet.ogg"
                                    "I twisted the knife and tore his flesh apart." with vpunchtiny
                                    p "Justice is real if I make it real."
                            if lover > 4:
                                "A strange little laugh escaped my lips."
                                p "You really are kind of cute like that~"
                            if meme:
                                show computer meme1 with quickdissolve
                            else:
                                show computer upload with quickdissolve
                            hide strade
                            "I was interrupted by a light flashing on the other side of the room."
                            "I looked towards the light and saw his computer had woken up."
                            "A little pop-up read \"Upload Complete.\""
                            p "What's this?"
                            s night torture smug "Hehng... Why don't you watch it and find out?"
                            "I searched the screen, trying not to get lost in the multiple windows full of file lists and code."
                            if meme:
                                show computer meme2
                                "The hell is this ugly ass game?"
                                "The eyes are really creepy..."
                                show computer end
                                "I closed it."
                            "I saw a video file on the desktop."
                            p "'Feb_Anna_Gutting'..."
                            s "That's it."
                            "I ground my teeth. It didn't take a rocket scientist to guess what was in this file."
                            "I thought about ignoring him and leaving it."
                            "But then I got a better idea."
                            p "Okay, Strade."
                            if lover > 4:
                                p "Let's watch it together~"
                            else:
                                p "Let's watch it."
                            if meme:
                                p "GET READY FOR THE 4D EXPERIENCE!"
                            show computer anna1
                            "I clicked the file and the video started."
                            "I instantly recognized the basement."
                            "But in my usual spot, there was someone else."
                            "It was a woman, she had dark hair and a softer build."
                            "Like me, she was in nothing but underwear."
                            "But the details I noticed the most were her injuries."
                            "Fresh stitches and bloody bandages adorned her."
                            "One bandage was over half of her face, covering what I could only assume was a missing eye."
                            "She was shaking and crying and begging to be let go."
                            "I gulped and almost turned away."
                            "{i}No. She's already dead. And I am going to watch this.{/i}"
                            play sound "audio/sfx_squeeze.ogg"
                            "I gripped the hilt of my knife as if to choke it."
                            "This can be for her as much as it is for me."
                            show computer anna2
                            "Strade walked confidently into the shot."
                            "He was wearing almost the same outfit, except this time, a bulky mask covered his head."
                            "He spent some time showing off his captive."
                            s night torture wistful "She was so pretty..."
                            if lover > 5:
                                "I clenched the knife."
                                "Did he like her more than me!?"
                                "I shook my head and tried to concentrate on my plan." with hpunchtiny
                            else:
                                p "Shut up."
                            show computer anna3
                            "There!"
                            "It was the moment in the video I was waiting for."
                            "Strade had taken out his knife and cut a shallow line across Anna's belly."
                            show strade couch gutting1 with quickdissolve
                            "I paused the video and turned to Strade."
                            s "Too much for you, huh?"
                            "I could feel myself grinning wildly at him."
                            p "One step at a time, {i}buddy{/i}."
                            show strade couch gutting2 with quickdissolve
                            "I pushed his arms out of my way and pointed my knife at his belly."
                            show strade couch gutting3 with quickdissolve
                            "Then, with great concentration, I started a shallow cut on him."
                            "He struggled and hissed in pain, but it was fairly easy to continue the cut."
                            show strade couch gutting4
                            "Once it was done, I admired my handiwork."
                            "Blood started to trickle from him in rivulets."
                            "He was quiet. Confused."
                            hide strade with quickdissolve
                            "I went back to the computer and hit play."
                            show computer anna4
                            "The Strade in the video was talking, but I wasn't listening."
                            "I was only watching."
                            "Waiting."
                            s night torture fear "Wait- No, wait!"
                            "His voice was suddenly filled with panic."
                            "The real Strade was bargaining and begging behind me now."
                            "He must have figured out what I was doing."
                            if lover > 5:
                                p "You're really scared now!"
                                p "It looks good on you..."
                            else:
                                "I ignored him as I watched."
                            show computer anna5
                            "Strade pulled Anna's tongue out and held his knife up to it."
                            s night torture terror "REN!!!"
                            show computer anna6
                            if meme:
                                p "Dude, relax."
                                p "I'm just gonna cut you open and murder you."
                            else:
                                "Screams erupted all around me."
                                "Anna screamed in agony, the digital Strade screaming with her."
                                "Strade in the flesh screamed behind me as well, but it wasn't his usual bizarre echo of his victim's feelings."
                                "His scream was his own, for once."
                            play sound "audio/sfx_door_knock4.ogg" volume 0.3
                            "Strade lifted his bound legs and kicked at the wall before screaming for Ren again." with hpunchtiny
                            "I paused the video."
                            show strade couch gutting5 with quickdissolve
                            s "{size=30}REN!!!{/size}" with vpunchtiny
                            p "{i}Ren{/i} is not going to-"
                            play sound "audio/sfx_door_knock4.ogg" volume 0.5
                            "I heard a bang at the door leading down the stairs."
                            if night3_doorlock:
                                play sound "audio/sfx_door_knock3.ogg" volume 0.5
                                "Then I heard it bang a few more times."
                                "I chuckled and turned to Strade."
                                show strade couch gutting6
                                p "Ren's not coming."
                                p "I locked the door."
                                "Realization and terror crept onto Strade's face."
                                "And it filled me with excitement."
                                show strade couch gutting7 with quickdissolve
                                "I got into position over him." with vpunchtiny
                                show strade couch gutting8 with quickdissolve
                                play sound "audio/sfx_impact_soft.ogg"
                                "Then I shoved my knife in his mouth to force it open."
                                if meme:
                                    s "Hai oes he ife ell like hee?"
                                    "{nw}"
                                    show strade couch gutting7 with quickdissolve
                                    p "What?"
                                    s "Why does the knife smell like pee?"
                                    p "I kept it in the drain and you never let me use the bathroom."
                                    s "Oh..."
                                    show strade couch gutting8 with vpunchtiny
                                    p "Back in your mouth it goes!"
                                    s "Augh!"
                                show strade couch gutting9 with quickdissolve
                                play sound "audio/sfx_impact_soft2.ogg"
                                "Grabbing his tongue was difficult, but I didn't mind the challenge."
                                "I finally pinched it hard enough to pull it past his teeth."
                                "By now, his panic fell from his mouth in wordless noises."
                                "Just like Anna."
                                show red
                                pause 0.02
                                show red:
                                    linear 0.05 alpha 0.0
                                show strade couch gutting10
                                play sound "audio/sfx_cut.ogg"
                                "I positioned the blade and slashed it through." with hpunch
                                hide red
                                play sound "audio/sfx_gore_wet.ogg"
                                "A wet scream filled the basement and blood flowed from his mouth."
                                show strade couch gutting11 with quickdissolve
                                "His dead tongue dangled between my fingers and I wondered to myself."
                                "{i}That was so easy. I thought I'd be squeamish.{/i}"
                                "I expected something inside me to fight this."
                                "But there was nothing."
                                "He wailed pathetically as blood spurted between his lips and stained his teeth red."
                                "I'd better hurry up if I want to finish this; he's losing a lot of blood."
                                show computer anna6
                                hide strade with quickdissolve
                                "I left him to his choking and went back to the computer."
                                "Once again, the video took motion."
                                show computer anna7
                                "Video Strade, healthy and whole, held up his piece of tongue for the camera."
                                "I scoffed."
                                "Mine was already discarded on the floor."
                                show computer anna6
                                "He took his time playing around with Anna."
                                "Tears streaked down her face, and after squinting a bit, I could see tears running down his neck too."
                                if crier > 4 or lover > 4:
                                    "A smile tugged the corner of my mouth."
                                    "That's just like him."
                                else:
                                    if talker > 2:
                                        p "The fuck is wrong with you?"
                                        "I addressed him without even bothering to look back over my shoulder."
                                        "A wet gurgle was my only response."
                                    else:
                                        "I felt my mouth twist in disgust."
                                        "What the hell was wrong with him?"
                                "I started to feel impatient."
                                "A tiny voice in the back of my head wondered if that was what I should be feeling."
                                "I ignored it and devoted my full attention to my task."
                                show computer anna8
                                "Finally, video Strade made his next move."
                                "He returned to the shallow cut on Anna's belly."
                                show computer anna9
                                "He suddenly plunged his knife inside her gut."
                                show computer anna10
                                "Then he pulled it along the already bleeding line, like it was a guide."
                                "I ignored the audio and her face."
                                "I blocked it out and focused my attention like a laser."
                                "I watched the motion of his hands."
                                "I watched the path the blade took through her flesh."
                                show computer anna11
                                "As her struggling weakened, he plunged his thick fingers into the bleeding opening."
                                show computer anna12
                                "He pulled a slimy mass of intestines from inside her."
                                "My own stomach threatened to flip, but I pushed the sensation down."
                                "Clenching my jaw, I continued watching."
                                "Cataloguing his motions exactly."
                                "A whimper followed by wet drips behind me reminded me of my focus."
                                "I expected him to finish with her, but he moved again."
                                show computer anna13
                                "He used his knife to saw off a handful of internal organs from her."
                                show computer anna14
                                "Then he held her by the hair and shoved the bloody mass into her mouth."
                                "She wasn't struggling anymore."
                                "He kept fumbling with the flesh in her mouth, but at that point it was clear she was passing out."
                                "It was over."
                                show computer end
                                "I closed the video."
                                show strade couch gutting12 with quickdissolve
                                "Then I turned back to Strade, still alive and struggling on the couch."
                                p "Well, Strade,"
                                "I approached him until I was looming over his belly."
                                show strade couch gutting13
                                p "You know what comes next, don't you?"
                                "A gurgling scream was plenty confirmation for me."
                                "I played the video in my mind and followed along."
                                show strade couch gutting14 at pulse
                                play sound "audio/sfx_knife_stab.ogg"
                                "I plunged the knife in, just as he did." with vpunch
                                show strade couch gutting15
                                play sound "audio/sfx_gore_wet.ogg"
                                "His screaming continued as I followed the line of blood and cut him open."
                                "I leaned down."
                                p "Do you remember the next part?"
                                "He coughed, yelled, and shook his head vigorously."
                                "Knowing that he'd never say another word without his tongue was satisfying."
                                show strade couch gutting16
                                play sound "audio/sfx_impact_soft2.ogg"
                                "I shoved my finger inside him, just as he had done."
                                "I was shocked at how hot he was inside."
                                "Everything was wet, warm... and moving."
                                "I couldn't help but laugh."
                                "I knew I sounded a little insane, but I didn't care."
                                show strade couch gutting17
                                play sound "audio/sfx_gore_wet.ogg"
                                "I grasped a handful of his guts and pulled them out slowly."
                                "For a moment I worried that I wasn't grabbing the right organs."
                                "I had no idea what he grabbed, or what was in my hand."
                                "But I supposed that detail wouldn't matter as much."
                                "The mass threatened to slip from my fingers."
                                show strade couch gutting18
                                "I had to grab harder to pull it out- It seemed to try and retreat back inside him." with vpunchtiny
                                "With a hunk of slimy intestine pulled out far enough to cut, I finally got back to work."
                                show strade couch gutting19
                                play sound "audio/sfx_gore_bite.ogg"
                                "I sawed through the mass until I was left with a piece the right size for his mouth."
                                "I looked back up at him and saw he was awake, but his eyes were glossing over."
                                p "We're not done yet! Open wiiiide~"
                                hide strade
                                show strade couch gutting20
                                play sound "audio/sfx_gore_wet.ogg"
                                "I smashed his innards into his mouth with great relish." with vpunch
                                "He tried to turn his head, but I gripped a handful of his hair and slammed it backward."
                                "His mouth opened wide and I shoved the gristly mass inside."
                                "I kept my hand over his twitching mouth and watched him struggle to breathe."
                                show strade couch gutting21
                                "By now we were both covered in his blood."
                                "All the heat, screams, moans, and blood."
                                "Began to fade."
                                "His pulse slowed under my fingertips."
                                "And then,"
                                stop music fadeout 0.5
                                "It stopped."
                                show strade couch gutting22 with quickdissolve
                                "I took in a deep breath."
                                "I hadn't realized I'd been holding it."
                                scene mancave dark corpse with dissolve
                                "I slowly straightened up."
                                "And I looked down at his corpse."
                                "The quiet hum of his computer was the only sound left."
                                if lover > 4:
                                    p "Oh... Strade."
                                    p "It's a little sad it had to end this way."
                                    p "But I won't forget you."
                                else:
                                    "After a moment of thought, I spat on him."
                                    p "See you in Hell, you piece of shit."
                                if interrogate:
                                    "I grabbed the keys from the table."
                                else:
                                    "The next moments were spent searching the room, and easily finding his keys nearby."
                                scene basement dark:
                                    xalign 0.2
                                    yalign 0.2
                                with dissolve
                                play sound "audio/sfx_door_open.ogg"
                                "I took them to the door of the basement, unlatched the lock on my side, and eventually unlocked the door fully."
                                scene black with dissolve
                                stop ambient fadeout 0.5
                                "I emerged into a nauseatingly normal suburban home."
                                "I looked and listened for the human-fox Ren."
                                "But there was nothing."
                                "I assumed he heard what I had done."
                                "Maybe he's scared."
                                "I scoffed."
                                "Well, it's his house now, I guess."
                                "I found the door outside."
                                play sound "audio/sfx_sidedoor_open.ogg"
                                "And with no resistance at all, I opened it."
                                "And I stepped outside into the cool night air."
                                "I wiped the blood off my hands, and started limping down the street."
                                if achievement.has("ach_bloody_hands") != True:
                                    $ persistent.ach_bloody_hands = True
                                    $ achievement.grant("ach_bloody_hands")
                                    $ renpy.notify("{image=diamond} Achievement Unlocked: BLOODY HANDS")
                                    init:
                                        $ achievement.register("ach_bloody_hands")
                                        $ achievement.sync()
                                        $ renpy.save_persistent()
                                        if persistent.ach_bloody_hands == True and achievement.has("ach_bloody_hands") != True:
                                            $ achievement.grant("ach_bloody_hands")
                                            $ achievement.register("ach_bloody_hands")
                                            $ achievement.sync()
                                play music survivalbloody
                                $ deathmessage = "And your hands are bloody"
                                $ persistent.endings.add("And your hands are bloody")
                                $ renpy.save_persistent()
                                jump survive
                            else:
                                play sound "audio/sfx_light.ogg"
                                "A click followed by fast, light footsteps made me freeze in place."
                                scene mancave interior
                                show ren night3 surprised
                                play sound "audio/sfx_sidedoor_open.ogg"
                                "Ren burst through the door." with hpunchtiny
                                r "What... the fuck..?"
                                show ren night3 surprised2
                                s night torture terror "Kill [player_name]!"
                                show ren night3 surprised
                                p "You don't have to do anything."
                                p "Just go back upstairs, and this will be over."
                                show ren night3 worried2
                                s pleading "Ren... my fox-"
                                s "Help me."
                                if ren_love > 2:
                                    r night3 worried "..."
                                    r protect "Run."
                                    p "But-"
                                    r protect2 "{b}GET OUT OF HERE!{/b}" with vpunch
                                    "His body was twitching."
                                    "Suddenly my knife didn't feel so comforting."
                                    show ren night3 protect3
                                    s night torture terror "Don't let [player_name] get out! KILL-"
                                    if achievement.has("ach_rens_sacrifice") != True:
                                        $ persistent.ach_rens_sacrifice = True
                                        $ achievement.grant("ach_rens_sacrifice")
                                        $ renpy.notify("{image=diamond} Achievement Unlocked: REN'S SACRIFICE")
                                        init:
                                            $ achievement.register("ach_rens_sacrifice")
                                            $ achievement.sync()
                                            $ renpy.save_persistent()
                                            if persistent.ach_rens_sacrifice == True and achievement.has("ach_rens_sacrifice") != True:
                                                $ achievement.grant("ach_rens_sacrifice")
                                                $ achievement.register("ach_rens_sacrifice")
                                                $ achievement.sync()
                                    r night3 protect2 "{size=30}{b}RUN!{/b}{/size}" with vpunch
                                    "My body reacted before my mind could."
                                    scene basement dark:
                                        xalign 0.2
                                        yalign 0.2
                                    with quickdissolve
                                    stop music fadeout 0.5
                                    "I flew out of the dark room."
                                    play sound "audio/sfx_stair_creak.ogg"
                                    "I ran up the stairs, ignoring my injuries."
                                    "I heard them below."
                                    "But I didn't stop."
                                    stop ambient fadeout 0.5
                                    scene black with dissolve
                                    play sound "audio/sfx_door_open.ogg"
                                    play ambient outside fadein 0.5
                                    "I pushed the door at the top of the stairs open and emerged into an alien world."
                                    "A suburban home so normal, it was like a dream."
                                    if meme:
                                        "There was a bacon and egger still wrapped in the yellow paper on the counter in the kitchen."
                                        "I took it."
                                        p "I deserve this, damn it."
                                    "I easily spotted the entrance and ran to it."
                                    play sound "audio/sfx_sidedoor_open.ogg"
                                    "I flung it open and ran into the street."
                                    "For a split second I thought about Ren."
                                    "And then I kept running."
                                    if achievement.has("ach_clean_hands") != True:
                                        $ persistent.ach_clean_hands = True
                                        $ achievement.grant("ach_clean_hands")
                                        $ renpy.notify("{image=diamond} Achievement Unlocked: CLEAN HANDS")
                                        init:
                                            $ achievement.register("ach_clean_hands")
                                            $ achievement.sync()
                                            $ renpy.save_persistent()
                                            if persistent.ach_clean_hands == True and achievement.has("ach_clean_hands") != True:
                                                $ achievement.grant("ach_clean_hands")
                                                $ achievement.register("ach_clean_hands")
                                                $ achievement.sync()
                                    stop ambient fadeout 0.5
                                    play music survivalclean
                                    if meme:
                                        $ deathmessage = "And your hands are greasy"
                                    else:
                                        $ deathmessage = "And your hands are clean"
                                    $ persistent.endings.add("And your hands are clean")
                                    $ renpy.save_persistent()
                                    jump survive
                                else:
                                    r night3 worried "..."
                                    play music torturecombo fadeout 0.5 fadein 0.5
                                    show ren night3 attack
                                    pause 1.0
                                    show ren night3 attack2
                                    pause 0.5
                                    scene black
                                    show ren teeth:
                                        truecenter
                                        zoom 0.0
                                        alpha 1.0
                                        easein_expo 0.2 zoom 2.0 alpha 0.0
                                    pause 0.2
                                    play sound "audio/sfx_impact_thud.ogg"
                                    "A flash of teeth and claws." with vpunch
                                    "He'd tackled me to the ground before I even registered what happened."
                                    "I searched frantically for my knife."
                                    $ stat_health -= 20
                                    play sound "audio/sfx_gore_wet.ogg"
                                    "My search was cut short as claws tore through my abdomen." with vpunch
                                    "He wasn't the person who helped me before."
                                    "This was an animal."
                                    $ stat_health -= 20
                                    play sound "audio/sfx_clothing_short.ogg"
                                    "I screamed as he slashed through my flesh again." with vpunch
                                    "His hand shot out and clamped over my throat, cutting the scream short."
                                    "I fought frantically, my mind screaming nothing but survival."
                                    "Like prey."
                                    $ stat_health -= 20
                                    play sound "audio/sfx_gore_wet.ogg"
                                    "His claws sank into my neck as he tore into me with his other hand." with hpunch
                                    $ stat_health -= 20
                                    play sound "audio/sfx_gore_bite.ogg"
                                    "He tore me open, spilling my blood and everything else." with vpunch
                                    $ stat_health -= 20
                                    $ stat_sanity -= 100
                                    scene red with dissolve
                                    stop music fadeout 0.5
                                    stop ambient fadeout 0.5
                                    "Soon, all I could do was twitch on the floor as he tore my body apart."
                                    $ deathmessage = "You were torn to shreds"
                                    $ persistent.endings.add("You were torn to shreds")
                                    $ persistent.deathcounter += 1
                                    $ persistent.deathtokens += 1
                                    $ renpy.save_persistent()
                                    jump death
                        "Kill him":

                            show strade couch killstab prep with quickdissolve
                            if talker > 2 and lover >= fighter and lover >= crier:
                                p "Sorry... but this is how it has to be."
                            elif talker > 2 and fighter >= lover and fighter >= crier:
                                p "Time to die, asshole!"
                            elif talker > 2 and crier >= fighter and crier >= lover:
                                p "I think I understand you now."
                                p "And I think you and I both know this is the only option."
                            else:
                                pause 0.5
                            show strade couch killstab
                            play sound "audio/sfx_knife_stab.ogg"
                            stop music
                            "I plunged the knife into his chest." with vpunch
                            show strade couch killstab2 with quickdissolve
                            "I watched his body tense against the bonds and his jaw widen in a silent scream."
                            show strade couch killstab3 with quickdissolve
                            "He finally stopped pulling at the ties and stared at me."
                            "He moved his mouth."
                            "I instinctively leaned forward."
                            "He seemed like he was trying to talk."
                            show strade couch killstab4 with quickdissolve
                            "But all I heard was a rasping wheeze."
                            "I couldn't seem to move."
                            "I just watched him."
                            "He wasn't moving anymore either."
                            "We were frozen in this moment together, like a photograph."
                            "Until a thought dripped into my mind."
                            "I'm not here with him."
                            "I'm not here with anybody."
                            "{i}This is a dead body{/i}."
                            "The realization shook my body free from its stasis."
                            scene mancave dark corpse2 with quickdissolve
                            "I stepped back, once, twice."
                            if interrogate:
                                play sound "audio/sfx_rummage.ogg"
                                "I snatched the keys on the table."
                                "There was also a weird little metal remote with a red light."
                                "I decided to grab it too, for good measure."
                            else:
                                "But..."
                                "I can't get out of this basement by myself."
                                "My frantic gaze scanned all over him, but his boxers didn't seem to have anything in the pockets."
                                "I widened my search and started looking around him."
                                "There!"
                                "On a table next to the couch was a pile of objects."
                                "An empty glass, a weird remote, and a set of keys."
                                play sound "audio/sfx_rummage.ogg"
                                "I quickly snatched the keys, then after some consideration, took the remote as well."
                            "It had a switch, a button, and what looked like a scroll wheel."
                            "Flicking the switch lit up the tiny display and showed a number."
                            "4.3"
                            "I moved the wheel and the number changed."
                            "It went up to 10."
                            if meme:
                                "I pushed the button."
                                play sound "audio/sfx_upstairs_thump.ogg"
                                pause 1.5
                                "I heard a muffled thump and scream from upstairs."
                                r empty "{size=10}{color=666666}Addsdlasjkghhhkkk FUCK!{/color}{/size}" with vpunchtiny
                                p "Oop."
                            else:
                                "My finger hovered over the button."
                                "Then I thought better of it and turned the switch off."
                            "I'm getting distracted- I need to get the fuck out of here!"
                            scene basement dark:
                                xalign 0.2
                                yalign 0.2
                            with dissolve
                            play sound "audio/sfx_stair_creak.ogg"
                            "I fled the dark room and hobbled up the staircase as quickly as my injuries would allow."
                            "I fumbled with the keys for a moment before calming myself down."
                            "He's not coming back."
                            play sound "audio/sfx_door_lock.ogg"
                            "I tried a few keys until one fit the lock and turned."
                            play sound "audio/sfx_door_open.ogg"
                            stop ambient fadeout 0.5
                            scene black with dissolve
                            "I stepped into a dark house."
                            "Like any other middle class suburban house."
                            "Even the decor was... painfully average."
                            "Something about that upset me."
                            "But I pushed it down and moved forward."
                            "I easily found the unguarded door."
                            "I thought for a moment about Ren."
                            play sound "audio/sfx_sidedoor_open.ogg"
                            "I sighed and pushed the door open."
                            "Ren can take care of himself now."
                            play ambient outside fadein 0.5
                            "I stepped outside into the night and felt a breeze on my face."
                            "I walked down the road, injured and in my underwear."
                            "Eventually, the sun stained the sky red."
                            "A passing motorist saw me and stopped."
                            "They took me to a gas station."
                            "... I was going home."
                            if achievement.has("ach_bloody_hands") != True:
                                $ persistent.ach_bloody_hands = True
                                $ achievement.grant("ach_bloody_hands")
                                $ renpy.notify("{image=diamond} Achievement Unlocked: BLOODY HANDS")
                                init:
                                    $ achievement.register("ach_bloody_hands")
                                    $ achievement.sync()
                                    $ renpy.save_persistent()
                                    if persistent.ach_bloody_hands == True and achievement.has("ach_bloody_hands") != True:
                                        $ achievement.grant("ach_bloody_hands")
                                        $ achievement.register("ach_bloody_hands")
                                        $ achievement.sync()
                            stop ambient fadeout 0.5
                            play music survivalbloody
                            $ deathmessage = "And your hands are bloody"
                            $ persistent.endings.add("And your hands are bloody")
                            $ renpy.save_persistent()
                            jump survive
                        "Interrogate him" if crier > 4 and interrogate == False:
                            $ interrogate = True
                            p "I think you can answer a couple of my questions now."
                            s "..."
                            if meme:
                                p "What's in that other room?"
                                s zipties knife6 "Huh? What other room?"
                                p "Don't play dumb, asshole!"
                                p "The door by the foot of the stairs!"
                                s zipties knife9 "OH!"
                                s zipties knife8 "It's just a bathroom."
                                p "... Then why does it have a picture of a gear on it?"
                                s "It's a joke."
                                p "Explain."
                                s zipties knife7 "Like those funny signs on public bathrooms where they have a screw and a nut."
                                s "You know, to show it's men's and women's."
                                s "The bathroom isn't just for men or women so it's a gear."
                                s zipties knife9 "Pretty good right???"
                                show strade zipties knife6
                                p "No, Strade, that's dumb."
                                "I sighed."
                                p "Okay, next question."
                                p "What is Ren's deal?"
                                s zipties knife7 "You met Ren!?"
                                show strade couch zipties knife4
                                play sound "audio/sfx_shuffle.ogg"
                                p "I'm asking the questions! I have the knife!" with vpunchtiny
                                s zipties knife6 "Okay!"
                                s zipties knife8 "Ren is my special little guy."
                                p "I'm gonna kill you."
                                s zipties knife6 "I don't know what you want!"
                                s zipties knife7 "He's... I got him at a bar, just like you!"
                                s zipties knife8 "When I took his hat off and saw those ears, I knew I was lucky!"
                                p "But what is he!?"
                                s zipties knife7 "Uh... adorable?"
                                s zipties knife9 "Sometimes very frisky too!"
                                show strade zipties knife8
                                "I sighed louder."
                                p "Just tell me how to get out."
                                s "Keys are on the table."
                                p "Thank. You."
                            else:
                                p "How do I get out?"
                                s zipties knife5 "... There's a set of keys on the table."
                                "I flicked my gaze to the table and saw he hadn't lied."
                                p "Okay..."
                                show strade zipties knife6
                                p "I need to know a couple other things too."
                                p "Why did you do all of this?"
                                s zipties knife7 "Haven't you asked that already?"
                                s "Everyone always keeps asking why-"
                                p "Answer."
                                s "Why do people watch movies? Why do they go to theme parks?"
                                s zipties knife8 "I want to feel the extremes of life... over and over."
                                s "I want to feel the agony and terror."
                                s "When you're about to die, I want to feel that too."
                                show strade zipties knife6
                                p "I'M the one feeling it!" with vpunchtiny
                                s "But I can feel it too..."
                                s @ zipties knife7 "When I look at you, I can feel everything."
                                "I hissed in frustration."
                                p "Why are you like this!?"
                                "I paused and caught my breath."
                                p "Why {i}are{/i} you like this? Did something happen to you?"
                                s zipties knife7 "Happen?"
                                s "Life is exciting, that's what happened."
                                show strade zipties knife6
                                p "No!"
                                p "Did something hurt you, or- or did something change you?"
                                "I wasn't really sure what I was trying to ask anymore."
                                s zipties knife7 "Are you asking if I had a tragic past that turned me into a monster?"
                                p "..."
                                s zipties knife9 "Haha!"
                                s zipties knife8 "No. I had a lovely childhood."
                                s "I am who I am. That's all."
                                "I gripped the knife so tightly my knuckles turned white."
                                s zipties knife10 "You're about to cry."
                                "I clenched my teeth and forced myself not to cry."
                                "This isn't getting me anywhere..."
                            show strade couch zipties knife4
                            play sound "audio/sfx_shuffle.ogg"
                            "I shoved the knife against him to reassert our positions." with vpunchtiny
                            jump torturequestion
                        "???" if crier <= 4:
                            pass
                        "Spare him":
                            show strade couch killstab prep with quickdissolve
                            "I thought about hurting him."
                            "And part of me wanted to..."
                            stop music fadeout 1.0
                            if fighter > 3:
                                "But another part of me refused."
                                "And something told me to protect that part of myself."
                                "I took a long breath and tempered the malicious anger inside me."
                                "I'm not letting him have this too!"
                            else:
                                "But I just couldn't."
                                if lover > 3:
                                    "Another part of me actually cared about him."
                                    "Too much to hurt him."
                                else:
                                    "I don't think I can do that to someone... not even him."
                                "I gripped the handle of the knife for comfort, for protection."
                                "But not for malice."
                            show strade couch spare confused
                            p "All right, Strade."
                            p "I'm gonna leave. And you're gonna lie here."
                            if interrogate:
                                scene mancave dark sleeper:
                                    xalign 0.0
                                    yalign 1.0
                                    zoom 2.5
                                with quickdissolve
                                play sound "audio/sfx_rummage.ogg"
                                "I snatched the keys on the table."
                                "There was also a weird little metal remote with a red light."
                                "I decided to grab it too, for good measure."
                            else:
                                s explain "Basement's locked."
                                "I huffed in frustration and tilted the knife again."
                                s explain2 "I'm just telling you to take the keys on the table."
                                "{nw}"
                                scene mancave dark sleeper:
                                    xalign 0.0
                                    yalign 1.0
                                    zoom 2.5
                                with quickdissolve
                                "My eyes flicked to the table by the couch."
                                "There was a set of keys, just as he said."
                                "There was also a weird little metal remote with a red light."
                                play sound "audio/sfx_rummage.ogg"
                                "I snatched both."
                            "Strade seemed to have calmed down slightly."
                            s night spare nervous "You really won't kill me?"
                            "His voice carried a mix of fear and incredulity."
                            show strade couch spare confused with quickdissolve
                            "I looked back towards him, searching for something to say."
                            if fighter > 4:
                                p "... You're not worth it."
                            elif joker > 3:
                                p "... It's been a real blast."
                            elif lover > 5:
                                p "{size=15}... I'll miss you.{/size}"
                            else:
                                "But then, I decided I didn't have anything more to say to him."
                            scene basement dark:
                                xalign 0.2
                                yalign 0.2
                            with dissolve
                            play sound "audio/sfx_stair_creak.ogg"
                            "I walked out of the small dark room, and made my way up the staircase as quickly as my wounds would allow."
                            if night3_doorlock:
                                show basementdoor locked with quickdissolve
                                pause 0.1
                                show basementdoor
                                play sound "audio/sfx_door_lock.ogg"
                                "I quickly unlocked the door on my side."
                                "Then I pulled out a key as he started yelling from behind me."
                            else:
                                show basementdoor with quickdissolve
                                "I pulled out a key as he started yelling from behind me."
                            "At first I didn't care, but then I realized what he was shouting."
                            "\"REN\"."
                            play sound "audio/sfx_door_knock4.ogg" volume 0.3
                            "He was screaming the name over and over and thumping at a wall somehow."
                            play sound "<from 0 to 0.25>audio/sfx_door_rattle.ogg"
                            "I jammed a key in the lock." with vpunchtiny
                            "Wrong."
                            "His screaming continued."
                            play sound "<from 0.25 to 0.5>audio/sfx_door_rattle.ogg"
                            "Another one." with vpunchtiny
                            "Wrong."
                            if meme:
                                p "God damn it, what is this? Lawrence's apartment?"
                            "I started to hear other sounds in the house."
                            "Fuck!!!"
                            play sound "audio/sfx_door_lock.ogg"
                            "I finally managed to find a key that went into the lock and turned."
                            show ren night3 door silhouette
                            play sound "audio/sfx_door_open.ogg"
                            "The door swung open-" with hpunchtiny
                            show ren night3 door surprised with dissolve
                            play music ren fadein 0.5
                            r "What are you doing?"
                            hide screen bar_HP
                            hide screen bar_sanity
                            menu:
                                "\"Ren! He's tied up, we can get out of here!\"":
                                    $ ren_love += 2
                                    r night3 door surprised2 "What!?"
                                    r night3 door surprised "... Really?"
                                    show ren night3 door lookright
                                    "He looked to the side, flicking his focus to the hallway."
                                    r night3 door worried "My collar-"
                                    show ren night3 door surprised2
                                    s night spare scream "REN!"
                                    show ren night3 door worried
                                    p "He's tied up! He can't do anything!"
                                    show ren night3 door surprised
                                    s night spare scream "DON'T LET [player_name!u] GET OUT!"
                                    show ren night3 door worried
                                    p "Ren... you don't have to listen to him!"
                                    p "We can both get out of here..."
                                    r night3 door upset "..."
                                    r night3 door resolved "I'm sorry."
                                "\"Get out of my way, I'm leaving!\"":

                                    $ ren_love -= 3
                                    show ren night3 door angry
                                    "He saw the knife in my hand and immediately bristled."
                                    p "Step. Aside."
                                    show ren night3 door surprised2
                                    s night spare scream "REN!"
                                    show ren night3 door worried
                                    p "I don't want to hurt you."
                                    show ren night3 door surprised
                                    s night spare scream "DON'T LET [player_name!u] GET OUT!"
                            "The red light on his collar caught my eye."
                            show ren night3 door prelunge
                            play sound "audio/sfx_light.ogg"
                            if meme:
                                p "Ren, don't be such a fuckin' cuck!"
                            "I pulled out the remote and flicked the switch on it."
                            show ren night3 door prelunge2
                            "Seeing the remote snapped whatever composure Ren had left."
                            show ren night3 door shockstruggle with vpunch
                            play music struggle
                            if persistent.timermenus:
                                hide screen bar_HP
                                hide screen bar_sanity
                                window hide
                                $ renpy.choice_for_skipping()
                                $ _skipping = False
                                show screen struggle(4.0,0.5,"Shock Him!","struggle4win","struggle4lose")
                                $ renpy.pause(hard=True)
                            else:
                                hide screen bar_HP
                                hide screen bar_sanity
                                menu:
                                    "Shock him":
                                        label struggle4win:
                                            $ _skipping = True
                                            if persistent.timermenus:
                                                $ renpy.pause(1.0,hard=True)
                                                show screen bar_HP
                                                show screen bar_sanity
                                            if struggleminute == True and achievement.has("ach_tired_finger") != True:
                                                $ persistent.ach_tired_finger = True
                                                $ achievement.grant("ach_tired_finger")
                                                $ renpy.notify("{image=diamond} Achievement Unlocked: TIRED FINGER")
                                                init:
                                                    $ achievement.register("ach_tired_finger")
                                                    $ achievement.sync()
                                                    $ renpy.save_persistent()
                                                    if persistent.ach_tired_finger == True and achievement.has("ach_tired_finger") != True:
                                                        $ achievement.grant("ach_tired_finger")
                                                        $ achievement.register("ach_tired_finger")
                                                        $ achievement.sync()
                                        stop music
                                        play sound "audio/sfx_battery.ogg"
                                        show ren night3 door shocked:
                                            truecenter
                                            zoom 2.0
                                            easein 0.2 zoom 1.0
                                        "I slammed the button, and Ren immediately froze in place."
                                        scene black with dissolve
                                        "I didn't wait. I pushed him to the side and ran in the direction he looked before."
                                        if meme:
                                            p "Bye Ren! Figure your shit out and don't get weird while I'm gone!"
                                        play sound "audio/sfx_sidedoor_open.ogg"
                                        "I ran through a hallway to a door and pulled it open."
                                        play ambient outside fadeout 0.5 fadein 0.5
                                        "I saw the night sky."
                                        "I heard a groan of pain behind me."
                                        "After a short moment of consideration, I threw the remote back into the house towards Ren."
                                        "Then I ran outside."
                                        if achievement.has("ach_clean_hands") != True:
                                            $ persistent.ach_clean_hands = True
                                            $ achievement.grant("ach_clean_hands")
                                            $ renpy.notify("{image=diamond} Achievement Unlocked: CLEAN HANDS")
                                            init:
                                                $ achievement.register("ach_clean_hands")
                                                $ achievement.sync()
                                                $ renpy.save_persistent()
                                                if persistent.ach_clean_hands == True and achievement.has("ach_clean_hands") != True:
                                                    $ achievement.grant("ach_clean_hands")
                                                    $ achievement.register("ach_clean_hands")
                                                    $ achievement.sync()
                                        stop ambient fadeout 0.5
                                        pause 1.0
                                        play music survivalclean
                                        $ deathmessage = "And your hands are clean"
                                        $ persistent.endings.add("And your hands are clean")
                                        $ renpy.save_persistent()
                                        jump survive
                                    "Hesitate":
                                        label struggle4lose:
                                            $ _skipping = True
                                            $ specialcombustion = True
                                            if persistent.timermenus:
                                                $ renpy.pause(0.5,hard=True)
                                                show screen bar_HP
                                                show screen bar_sanity
                                            if struggleminute == True and achievement.has("ach_tired_finger") != True:
                                                $ persistent.ach_tired_finger = True
                                                $ achievement.grant("ach_tired_finger")
                                                $ renpy.notify("{image=diamond} Achievement Unlocked: TIRED FINGER")
                                                init:
                                                    $ achievement.register("ach_tired_finger")
                                                    $ achievement.sync()
                                                    $ renpy.save_persistent()
                                                    if persistent.ach_tired_finger == True and achievement.has("ach_tired_finger") != True:
                                                        $ achievement.grant("ach_tired_finger")
                                                        $ achievement.register("ach_tired_finger")
                                                        $ achievement.sync()
                                            show ren night3 door shockstruggle win
                                            stop music fadeout 0.2
                                            pause 0.5
                                            scene black
                                            play sound "audio/sfx_impact.ogg"
                                            "His clawed hands slammed into my chest." with vpunch
                                            play sound "audio/sfx_stairfall.ogg"
                                            show black with vpunch
                                            pause 0.2
                                            show black with vpunch
                                            pause 0.5
                                            $ stat_health -= 20
                                            play sound "audio/sfx_impact_bone.ogg"
                                            scene black with vpunchhard
                                            pause 3.0
                                            scene basement dark:
                                                xalign 0.5
                                                yalign 1.0
                                            with eyedissolve_open
                                            "I could see but I couldn't breathe."
                                            "My lungs refused to allow any air to enter."
                                            scene basement dark:
                                                yalign 1.0
                                                easein 1.0 yalign 0.6
                                                easeout 0.1 yalign 1.0
                                            camera:
                                                linear 0.5 blur 30
                                                linear 3.0 blur 0
                                            pause 1.1
                                            if health <= 0:
                                                jump renstradehealthdeath
                                            "As I tried to lift my head, the pain hit me in a devastating shockwave." with vpunchtiny
                                            if brokenleg:
                                                "I could tell that my barely set leg was fully broken again."
                                            else:
                                                "I couldn't tell if I had broken anything or not."
                                            "My lungs finally permitted a broken and shuddering inhale."
                                            if crier > 2:
                                                "I finally had the air to sob."
                                            else:
                                                "I sucked in air that felt like mustard gas."
                                            if meme:
                                                r scared down "Uhhhh... You alright?"
                                                p "*wheeze*"
                                                r miserable "Well."
                                                r "Maybe you shouldn't have called me a cuck, huh?"
                                                "I heard a set of footsteps approaching me."
                                            else:
                                                "Then I heard two sets of footsteps approaching me."
                                            jump combustion
                "Use knife":

                    jump night3_useknife
        else:
            label night3_useknife:
            show strade couch knife with quickdissolve
            "I felt the reassuring weight of the knife in my good hand."
            "This is it."
            play music reversal1 fadeout 0.2 fadein 0.2
            "This ends now."
            play music struggle
            if persistent.timermenus:
                hide screen bar_HP
                hide screen bar_sanity
                window hide
                $ renpy.choice_for_skipping()
                $ _skipping = False
                show screen struggle(5.0,1.0,"Kill Him!","struggle3win","struggle3lose")
                $ renpy.pause(hard=True)
            else:
                hide screen bar_HP
                hide screen bar_sanity
                menu:
                    "Kill him":
                        label struggle3win:
                            $ _skipping = True
                            if persistent.timermenus:
                                $ renpy.pause(1.0,hard=True)
                                show screen bar_HP
                                show screen bar_sanity
                            if struggleminute == True and achievement.has("ach_tired_finger") != True:
                                $ persistent.ach_tired_finger = True
                                $ achievement.grant("ach_tired_finger")
                                $ renpy.notify("{image=diamond} Achievement Unlocked: TIRED FINGER")
                                init:
                                    $ achievement.register("ach_tired_finger")
                                    $ achievement.sync()
                                    $ renpy.save_persistent()
                                    if persistent.ach_tired_finger == True and achievement.has("ach_tired_finger") != True:
                                        $ achievement.grant("ach_tired_finger")
                                        $ achievement.register("ach_tired_finger")
                                        $ achievement.sync()
                            show strade couch knife stab
                            play sound "audio/sfx_knife_stab.ogg"
                            stop music
                            "I plunged the knife into his chest." with vpunch
                            scene black
                            play sound "audio/sfx_clothing.ogg"
                            "An explosion of movement happened between us both, with him jolting awake and me jumping back." with hpunch
                            play sound "audio/sfx_impact_thud.ogg"
                            "Darkness, confusion, and noise twisted around me- until I was thrown to the floor." with vpunch
                            show strade couch knife pinned
                            show effect_bloodcough:
                                xalign 0.5
                                yalign 0.5
                                xoffset 320
                                yoffset 450
                            play music torturenight2 fadein 0.2
                            s "YO-AGHH!!!" with vpunchtiny
                            hide effect_bloodcough
                            "His angry scream became a cough."
                            "I was frozen in shock."
                            "He was supposed to die."
                            "I looked down at the hilt of the knife sticking out of him."
                            show strade couch knife pinchoke
                            play sound "audio/sfx_impact_soft2.ogg"
                            "His hands wrapped around my throat as I thrashed beneath him." with vpunchtiny
                            p "Get OF-hrrggkk!!!"
                            show strade couch knife pinchoke2
                            "He coughed again and blood splattered all over my face." with vpunchtiny
                            play sound "audio/sfx_impact_soft.ogg"
                            "I bucked against him and scratched at his arms." with vpunchtiny
                            "My severed finger stumps slid uselessly off his bulging muscles."
                            show strade couch knife pinchoke3
                            "His hands snaked up from my neck to the sides of my head."
                            play sound "audio/sfx_shuffle.ogg"
                            "I kicked, hitting his legs and groin- but even that didn't stop him." with vpunchtiny
                            show strade couch knife pinchoke4
                            "He lurched and coughed more blood on me, but his hands stayed on my head." with vpunchtiny
                            "His thumbs found my eyes."
                            $ stat_health -= 10
                            $ stat_sanity -= 20
                            scene red
                            play sound "audio/sfx_gore_wet.ogg"
                            "I screamed as they pushed into my sockets, crushing my eyes." with vpunchtiny
                            "Pain exploded from my head and I could no longer tell if the liquid covering my face was from me or him."
                            "I was screaming and he was coughing and growling."
                            $ stat_health -= 100
                            $ stat_sanity -= 100
                            play sound "audio/sfx_bone_snap.ogg"
                            stop music
                            stop ambient
                            "Then, in one swift motion, he twisted my head to the side." with hpunchhard
                            play sound "audio/sfx_clothing_short.ogg"
                            "I felt the snap, then the crush of his body landing on top of mine."
                            "Then, I felt nothing at all."
                            $ deathmessage = "You struck first but not last"
                            $ persistent.endings.add("You struck first but not last")
                            $ persistent.deathcounter += 1
                            $ persistent.deathtokens += 1
                            $ renpy.save_persistent()
                            jump death
                    "Hesitate":

                        label struggle3lose:
                            $ _skipping = True
                            if persistent.timermenus:
                                $ renpy.pause(1.0,hard=True)
                                show screen bar_HP
                                show screen bar_sanity
                            stop music fadeout 0.2
                            if struggleminute == True and achievement.has("ach_tired_finger") != True:
                                $ persistent.ach_tired_finger = True
                                $ achievement.grant("ach_tired_finger")
                                $ renpy.notify("{image=diamond} Achievement Unlocked: TIRED FINGER")
                                init:
                                    $ achievement.register("ach_tired_finger")
                                    $ achievement.sync()
                                    $ renpy.save_persistent()
                                    if persistent.ach_tired_finger == True and achievement.has("ach_tired_finger") != True:
                                        $ achievement.grant("ach_tired_finger")
                                        $ achievement.register("ach_tired_finger")
                                        $ achievement.sync()
                            "I stood there, knife dangling over his snoring body."
                            "My hand shook."
                            "Why!?"
                            "Why after everything... can't I..."
                            show strade couch sleep eyesopen
                            "The snoring stopped."
                            "His eyes were open."
                            show strade couch spare awake
                            play music suspensenight fadein 0.2
                            "His hand shot out and grabbed my wrist." with vpunchtiny
                            play sound "audio/sfx_knife_drop.ogg" volume 0.5
                            "I gasped as the knife clattered to the floor."
                            p "Wait, n-no! I wasn't-"
                            if strade_love >= 75 and any([joker_surprise,talker_surprise,fighter_surprise,lover_surprise,crier_surprise]):
                                $ spare_surprise = True
                                $ bound = True
                                $ knife = False
                                $ hiddenknife = False
                                s couch spare awake no "No..."
                                s "You really couldn't do it... could you?"
                                "I trembled in his grip."
                                p "I..."
                                p "I couldn't..."
                                show strade couch lay
                                play sound "audio/sfx_clothing_short.ogg"
                                if achievement.has("ach_this_is_romance") != True:
                                    $ persistent.ach_this_is_romance = True
                                    $ achievement.grant("ach_this_is_romance")
                                    $ renpy.notify("{image=diamond} Achievement Unlocked: THIS IS ROMANCE")
                                    init:
                                        $ achievement.register("ach_this_is_romance")
                                        $ achievement.sync()
                                        $ renpy.save_persistent()
                                        if persistent.ach_this_is_romance == True and achievement.has("ach_this_is_romance") != True:
                                            $ achievement.grant("ach_this_is_romance")
                                            $ achievement.register("ach_this_is_romance")
                                            $ achievement.sync()
                                "He suddenly yanked my wrist towards the couch, causing me to topple on top of him." with vpunch
                                "In the next moment, I was squeezed between his body and the back of the couch, held in his arms."
                                s couch lay question "So, how did you manage this?"
                                show strade couch lay
                                "I was so baffled by my new position that I didn't understand what he meant at first."
                                "But of course, he was asking how I escaped the pole."
                                p "I... cut the tape with the knife..."
                                s couch lay serious "And how did you get a knife?"
                                "The warmth and smell of sleep washed over me."
                                "I had almost forgotten what softness felt like..."
                                s couch lay question "[player_name]?"
                                p "Ah! I-I got the knife earlier and saved it..."
                                show strade couch lay
                                p "I was just scared- I wasn't-"
                                show strade couch lay laugh
                                "He squeezed me and chuckled."
                                s couch lay joy "Clever."
                                "My brain was screaming alarm signals."
                                "But my nerves and muscles were melting against him."
                                "His hands ran along my back, massaging me."
                                s couch lay love "You're so strange."
                                $ stat_love += (99 - strade_love)
                                s couch lay joy "Hard enough to survive this long, but too soft to kill me!"
                                show strade couch lay laugh
                                "I felt his laugh rumble through his whole body."
                                s couch lay love "So cute though..."
                                "I felt my cheeks get hot."
                                if meme:
                                    show strade couch lay surprise
                                    play sound "audio/sfx_meme_honk.ogg"
                                    "I reached around him, grabbed a big handful of ass, and squeezed."
                                    p "You like that, big boy?"
                                    s couch lay laugh "Haha!"
                                    show strade couch lay love
                                    "He squeezed me close."
                                if sex:
                                    s couch lay serious "Hm."
                                    show strade couchsex pin
                                    play music reversal3 fadeout 0.2 fadein 0.2
                                    play sound "audio/sfx_impact_soft.ogg"
                                    "Without warning, he shifted his weight and pulled me under him." with hpunch
                                    s "I want to see you squirm~"
                                    "My muscles went rigid."
                                    "I was suddenly aware of just how trapped I was between the couch and his body."
                                    s couchsex pin2 "I want to hear how you sound, too..."
                                    "My heart started pounding."
                                    "By now, I knew exactly what he meant."
                                    "I wasn't sure I was going to survive this time."
                                    if sexcg:
                                        show strade couchsex underwear with quickdissolve
                                    else:
                                        show black with quickdissolve
                                    play sound "audio/sfx_shuffle.ogg"
                                    "He sat back and pulled my underwear off my shaking legs."
                                    "I braced myself for his weight and pain-"
                                    "But he moved backwards."
                                    if sexcg:
                                        show strade couchsex oral1 with quickdissolve
                                    "His hands gripped my thighs and he shoved me towards the armrest of the couch." with vpunchtiny
                                    if meme:
                                        if sexcg:
                                            show strade couchsex meme1
                                        p "Woah woah!"
                                        p "Strade... I haven't had a shower in three days."
                                        if sexcg:
                                            show strade couchsex meme2
                                        s "I know."
                                    if sexcg:
                                        show strade couchsex oral2 with quickdissolve
                                    "I stared in shock as his face dipped down to my navel."
                                    "He bent down and licked just below my belly button, sending a shiver through my entire body."
                                    p "W... what are you-"
                                    "He glanced up just long enough to express his satisfaction with my confusion."
                                    if sexcg:
                                        show strade couchsex oral3 with quickdissolve
                                    "I gasped out loud as he dipped back down, this time to run his tongue along my most sensitive flesh."
                                    "My body jerked automatically, and his hands tightened on my thighs in response."
                                    if sexcg:
                                        s couchsex oral4 "Scared?"
                                    else:
                                        s night question "Scared?"
                                    p "I-I-"
                                    if sexcg:
                                        show strade couchsex oral3 with quickdissolve
                                    "He didn't wait for my response."
                                    "Instead, he pressed his lips to me and sucked."
                                    "My broken response fell apart into a moan."
                                    "He got what he wanted."
                                    "I squirmed under his hands and mouth."
                                    "My mind was being assaulted with sensations and thoughts I couldn't make sense of."
                                    "The most logical part of me was terrified of his teeth and his intentions."
                                    "But that part of me was being buried by the electric heat of pleasure."
                                    "He licked and sucked me greedily, sending wave after wave of sparks into my core."
                                    "I started shaking, still unsure if I could relax."
                                    "He was aggressive... but he wasn't sloppy."
                                    "My breathing started to hitch with whimpers."
                                    "I couldn't help it."
                                    "Every time I moved or made a sound, he repeated his motion."
                                    "Testing me."
                                    "His tongue responded to my reactions with mechanical precision."
                                    "He was learning my body like a blueprint."
                                    "My mind was being laid open before him."
                                    "Like my legs under his palms."
                                    "I was panting now."
                                    "The softness of his lips... The texture of his tongue..."
                                    "I was falling apart and losing myself."
                                    "The logic in me was drowning."
                                    "A hundred thousand meters deep, the pressure was crushing me."
                                    "I gasped and gripped the couch for mercy."
                                    if sexcg:
                                        show strade couchsex oral5
                                    p "Str- Ahhn- Stop..."
                                    p "I'm gonna... I can't..."
                                    if sexcg:
                                        show strade couchsex oral6
                                    "His nails dug into my legs."
                                    "He refused to part from me, but he didn't need to."
                                    "I knew exactly what he was saying."
                                    "He'd figured me out now."
                                    "His tongue ran over my throbbing heat."
                                    camera:
                                        linear 0.5 blur 50
                                        linear 3.0 blur 0
                                    "The abyssal pressure crashed over me and sent me over the edge."
                                    "I cried out, almost the same as my screams of torture."
                                    if sexcg:
                                        show strade couchsex oral3 with quickdissolve
                                    "He stayed pressed deep against me as my orgasm tore me apart."
                                    "I don't know if it was the fear, the pain of my broken body, or something else."
                                    "But I never came like that before."
                                    if sexcg:
                                        show strade couchsex oral7 with quickdissolve
                                    "Finally, as the aftershock faded into afterglow, he rose."
                                    "Licking his lips."
                                    "I shrank beneath him."
                                    scene black with quickdissolve
                                    pause 0.5
                                    show strade couch lay relax with quickdissolve
                                    "But he just pulled up my underwear and laid with me, laughing lightly." with hpunchtiny
                                    "The hazy pleasure fogged my mind."
                                    "I didn't have the energy to be confused anymore."
                                    "I just let myself sink into him."
                                else:
                                    show strade couch lay relax
                                    play music reversal3 fadeout 0.2 fadein 0.2
                                    "What the hell is happening?"
                                    "I expected him to get up and pull me into the dark, or to grab my neck and squeeze."
                                    "But he didn't."
                                    "He nestled against me, breathed in near my neck and sighed."
                                    "All he did was hold me and rub my back."
                                "Despite the warning bells in my head, I started to doze."
                                "The warmth and comfort was too much."
                                "A different darkness closed around me like a blanket."
                                s couch lay "Mmm."
                                s couch lay serious "I guess I can't let you sleep here."
                                s "That would be... ah... irresponsible."
                                "{nw}"
                                show strade couch spare awake dragging3 with dissolve
                                play music suspensenight fadeout 0.5 fadein 0.5
                                "He got up lazily and pulled me to my shaking feet beside him."
                                s "Come on."
                                "{nw}"
                                scene basement dark
                                show strade nightblue knowing
                                with dissolve
                                "He pulled me into the main basement with a pointed glance at the pole."
                                if meme:
                                    "I pouted at the sight of the pole."
                                    p "Can I at least have a blanket?"
                                    p "Or some kind of video game?"
                                    p "Or a bucket to-"
                                    s nightblue laugh "Ha!"
                                    show strade nightblue knowing
                                    s "No."
                                else:
                                    "A whimper fell out of my lips before I could stop it."
                                    "I surprised myself at how much I wanted to just stay with him."
                                    "Somewhere soft..."
                                    s nightblue laugh "Ha! Don't be like that."
                                    show strade nightblue knowing
                                    "I nodded."
                                    "I knew the position I was in. The mercy he was showing."
                                show basement dark:
                                    easein_bounce 0.3 yalign 0.4
                                show strade nightblue knowing:
                                    easein_bounce 0.3 yoffset 10
                                "I obediently sat down in front of the pole."
                                "Then I put my arms behind me, ready to be bound."
                                s nightblue warm "{i}There's a good pet.{/i}"
                                show strade nightblue warm at leaveright
                                hide strade
                                play sound "audio/sfx_tape_pull.ogg"
                                "He retrieved the tape and wrapped it around my wrists."
                                "Firmly, but not as tight as before."
                                if meme:
                                    p "Can I have a kiss goodnight?"
                                    s night question "Really?"
                                    p "<:3c"
                                    s night warm "..."
                                    "He leaned down and kissed my forehead."
                                    s "Now rest."
                                else:
                                    s night "Just rest."
                                "I wanted to ask if anything had changed."
                                "If I could ever be on that couch with him again."
                                "But I bit my tongue."

                                if liebchen:
                                    s night warm "Good night, mein liebchen."
                                else:
                                    s night warm "Good night, [player_name]."
                                "I couldn't push my luck anymore."
                                stop music fadeout 0.5
                                play sound "audio/sfx_sidedoor_close.ogg"
                                "I heard the door close and the latch click."
                                "The floor was so cold and hard."
                                "My body shivered."
                                "I tried to remember the couch."
                                "I tossed my shame away and I fantasized about it."
                                "About him."
                                scene black with dissolve
                                "I didn't even know when I fell asleep."
                                stop ambient fadeout 0.5
                                show pitchblack onlayer screens zorder 200 with quickdissolve
                                pause 2.0
                                hide pitchblack onlayer screens with quickdissolve
                                jump day4
                            else:
                                s couch spare awake no "No... you weren't."
                                "His voice was sluggish, like he was still waking up."
                                show strade couch spare awake dragging with quickdissolve
                                "He slowly stood up, holding my wrist the entire time."
                                "I winced as his grip got tighter and tighter."
                                p "Strade, please-"
                                s "How did you slip out of that tape?"
                                "My mouth was too dry to speak."
                                "He looked at the knife on the floor and back to me."
                                s couch spare awake dragging2 "I guess it's too risky to keep you."
                                p "NO! WAIT!"
                                scene basement dark with dissolve
                                "He dragged me by the wrist into the basement."
                                "I pulled and clawed at his arm, but I was still too weak."
                                show basement dark:
                                    easein_bounce 0.25 yalign 0.8
                                play sound "audio/sfx_impact_thud.ogg" volume 0.5
                                "He tossed me towards my usual spot, and I stumbled, falling right into it."
                                jump combustion
    else:

        "My heart jumped into my throat."
        "I battled the panic inside that threatened to reveal me and wake him."
        "It's locked... It's fucking locked."
        "There's nothing I can do."
        show basement dark:
            easein 0.5 xalign 0.5 yalign 0.5
        "I dragged myself back to the middle of the basement."
        if nightsearch_stairs:
            jump night3_search
        else:
            "I let despair calm my body and quiet my mind."
            "There's nothing left that I can do."
            jump night3_rest
label day4:
    $ save_name = "Day 4 - " + player_name
    $ _skipping = True
    if strade_love >= 80 and (sum([joker_surprise,talker_surprise,fighter_surprise,lover_surprise,crier_surprise,spare_surprise]) > 1):
        show basement
        show strade
        with eyedissolve_open
        pause 0.5
        play ambient basement fadein 0.5
        play music suspense fadein 0.5
        s bigsmile "Good morning, beautiful!"
        hide strade with quickdissolve
        show basement:
            yalign 0.5
            xalign 0.5
            easein 0.5 yalign 0.4
        pause 0.5
        show strade knee gentle with quickdissolve
        "I flinched away from him."
        if bound:
            "I caught my weight with my good hand on the ground."
            p "You... untied me?"
            s "That's right. I wanted to have a chat with you!"
        else:
            s knee sadistic "I noticed you were untied."
            if knife:
                s "And I took that knife."
            "I opened my mouth to protest, but he continued."
            s knee gentle "I wanted to have a chat with you."
        "I gulped and tried to wake my brain up to prepare myself for the inevitable torture."
        "Outwardly, I simply nodded at him."
        s knee thinking "Well, the truth is, I was planning to kill you today."
        "I stayed perfectly still as I ran his words through my mind."
        show strade knee
        p "\"Was\"?"
        s knee thinking "Well..."
        s knee gentle "I'm a very curious person."
        s knee sadistic "I have to know how people work."
        s knee wistful "I am, ahh... obsessed."
        s "And I've pulled quite a few people apart, trying to find out exactly how they work."
        s knee serious "I usually find out. People can be so simple."
        s knee "But you..."
        s knee sadistic "Are not simple."
        if joker_surprise:
            $ keep_surprise_1 = "joker"
        if talker_surprise:
            if keep_surprise_1 == "":
                $ keep_surprise_1 = "talker"
            else:
                $ keep_surprise_2 = "talker"
        if fighter_surprise:
            if keep_surprise_1 == "":
                if fighter_surprise_positive:
                    $ keep_surprise_1 = "fighterpositive"
                else:
                    $ keep_surprise_1 = "fighternegative"
            else:
                if fighter_surprise_positive:
                    $ keep_surprise_2 = "fighterpositive"
                else:
                    $ keep_surprise_2 = "fighternegative"
        if lover_surprise:
            if keep_surprise_1 == "":
                if lover_surprise_positive:
                    $ keep_surprise_1 = "loverpositive"
                else:
                    $ keep_surprise_1 = "lovernegative"
            else:
                if lover_surprise_positive:
                    $ keep_surprise_2 = "loverpositive"
                else:
                    $ keep_surprise_2 = "lovernegative"
        if crier_surprise:
            if keep_surprise_1 == "":
                if crier_surprise_positive:
                    $ keep_surprise_1 = "crierpositive"
                else:
                    $ keep_surprise_1 = "criernegative"
            else:
                if crier_surprise_positive:
                    $ keep_surprise_2 = "crierpositive"
                else:
                    $ keep_surprise_2 = "criernegative"
        if spare_surprise:
            if keep_surprise_1 == "":
                $ keep_surprise_1 = "spare"
            else:
                $ keep_surprise_2 = "spare"
        $ keep_surprise_storage = keep_surprise_2
        $ keep_surprise_2 = ""
        call surprise_looper from _call_surprise_looper
        s knee gentle "That told me that there was more to you."
        s knee -gentle "Something a bit more complicated."
        s "On top of that,"
        $ keep_surprise_2 = keep_surprise_storage
        $ keep_surprise_1 = ""
        call surprise_looper from _call_surprise_looper_1
        s knee laugh "That was such a surprise!"
        s knee -laugh "I was so excited!"
        s knee gentle "I love many complicated things about you."
        s "So, you understand, I can't kill you yet."
        s "I want to keep you around."
        "I could hardly understand what I was hearing."
        "Is this some kind of trick..?"
        s knee serious "Anyway, having you on the floor down here won't work anymore."
        s "You need food and a bath."
        s knee sadistic "So, I have an offer for you."
        "I nodded again, slowly, trying not to show how desperate I was for the comfort he promised."
        s "I've built another collar. It's like Ren's."
        if ren_name == "???":
            s knee "Ah-"
            s knee wistful "Ren is my other housemate."
            s knee sadistic "You will meet him soon- maybe you will become friends!"
        else:
            s knee "You remember Ren, yes?"
            if rennoncon:
                s knee sadistic "You've already gotten to know each other pretty well..."
            else:
                s knee sadistic "Yes, he told me he'd already visited you..."
            if ren_love > 2:
                s knee -sadistic "He seemed pretty excited when I told him I wanted to keep you."
                s knee gentle "Apparently I'm not the only one smitten with you!"
            elif ren_love > -1:
                s "He seemed a little unsure about you."
                s knee -sadistic "But I bet you'll be friends quickly!"
            else:
                s knee serious "He seemed a bit grumpy about the whole thing."
                s knee thinking "It may be a good idea to be friendly with him."
                s sadistic "He may be short, but he can be a bit... dangerous."
        show strade knee
        if lover < 5:
            "I tried to smile and nod encouragingly, but I'm sure my fear still showed all over my face."
        else:
            if ren_name != "???" and ren_love < 0:
                if meme:
                    p "Who cares about that horrendous little ginger twink!"
                    p "In fact, I think you should {i}get rid{/i} of him."
                    p "Just me and you. Strade and [player_name]."
                    p "I could be your {i}everything~{/i}..."
                else:
                    p "I'm not worried about Ren."
                    p "I just want to be with you..."
            else:
                "I nodded again, eagerly."
        show strade laugh
        "He laughed warmly, I was sure now that he could read my emotions like a book."
        show strade collar:
            yalign 0.0
        with quickdissolve
        play music submenu fadeout 0.5 fadein 0.5
        "Then he picked up a thick metal collar."
        if lover < 3:
            "The oppressive shape dampened my rising spirits immediately."
        s collar2 "This collar will shock you and kill you if you try to leave the house."
        s collar3 "I will also shock you if you... make any trouble."
        show strade collar3:
            easein 0.3 yalign 1.0
        pause 0.3
        s collar2 "Do you understand?"
        show strade collar4
        play sound "audio/sfx_collar.ogg"
        pause 0.5
        if achievement.has("ach_collar") != True:
            $ persistent.ach_collar = True
            $ achievement.grant("ach_collar")
            $ renpy.notify("{image=diamond} Achievement Unlocked: COLLAR")
            init:
                $ achievement.register("ach_collar")
                $ achievement.sync()
                $ renpy.save_persistent()
                if persistent.ach_collar == True and achievement.has("ach_collar") != True:
                    $ achievement.grant("ach_collar")
                    $ achievement.register("ach_collar")
                    $ achievement.sync()
        hide screen bar_sanity
        hide screen bar_HP
        menu:
            "\"I understand. I accept.\"":
                show strade collar4:
                    easein 0.3 yalign 0.0
                "He made the choice clear."
                "Obedience, or death."
                s collar5 "Good!"
                "{nw}"
                play sound [ "<silence .5>", "audio/sfx_collar_close.ogg"]
                scene black with dissolve
                "He reached out and clicked the collar closed around my neck."
            "???" if lover <= 3:
                pass
            "\"Yes, please put it on me!\"" if lover > 3:
                show strade collar4:
                    easein 0.3 yalign 0.0
                "I bared my neck for him."
                "Just the thought of the bath alone was heaven."
                s collar6 "Haha! You're so eager!"
                show strade collar4
                p "Of course I am! I-I..."
                p "I want to go upstairs, I want to sleep somewhere soft..."
                show strade collar7
                p "{size=15}I want to be close to you...{/size}"
                scene black with dissolve
                play sound [ "<silence .5>", "audio/sfx_collar_close.ogg"]
                "He reached out and clicked the collar closed around my neck."
                "It felt heavy... but right."
                s empty "Good."
                "He kissed me gently on the forehead."
            "\"And if I say no..?\"":
                show strade collar4:
                    easein 0.3 yalign 0.0
                pause 0.5
                s collar5 "Then I'll kill you."
                s "Right now."
                show strade collar4
                "I knew that's what he was going to say..."
                "But it still felt like a cinder block pulling me under a river."
                show strade collar4:
                    easein 0.3 yalign 1.0
                "I looked down at my broken body."
                "I can't fight him anymore."
                "And I can't just... die."
                show strade collar4:
                    easein 0.3 yalign 0.0
                p "Okay."
                "My voice wavered and cracked."
                p "I'll do it."
                s collar5 "Good."
                "{nw}"
                play sound [ "<silence .5>", "audio/sfx_collar_close.ogg"]
                scene black with dissolve
                "He reached out and clicked the collar closed around my neck."
                s empty "Maybe you will learn to love it!"
                "It felt heavy and cold."
            "\"I do~\"" if joker > 2:
                show strade collar4:
                    easein 0.3 yalign 0.0
                "I grinned awkwardly."
                s collar6 "Ah hahaha!"
                s collar5 "Yes..."
                s collar7 "Until death do we part."
                "{nw}"
                scene black with dissolve
                play sound [ "<silence .5>", "audio/sfx_collar_close.ogg"]
                "He reached out and clicked the collar closed around my neck."
            "???" if joker <= 2:
                pass
        stop music fadeout 0.5
        stop ambient fadeout 0.5
        s empty "I look forward to our time together."
        s empty "For the rest of your life~"
        play music survivalchained
        $ deathmessage = "You belong to him now"
        $ persistent.endings.add("You belong to him now")
        $ renpy.save_persistent()
        jump survive
    else:
        s knowing "Good morning!"
        show basement
        show strade knowing
        with eyedissolve_open
        play ambient basement fadein 0.5
        play music suspensestrade fadein 0.5
        "I struggled to open my eyes and focus on the voice dragging me out of sleep."
        if not bound:
            "I tried to move my arms and found that I was bound to the central pole again." with hpunchtiny
            s "Yes, I noticed you were messing around a little down here."
            if knife:
                s smirk "I took that knife too."
            s knowing "Seeing that made me feel a little bit curious."
            s "Still... heh."
        s lookdown "You're not looking so good..."
        s smirk "But that's all right."
        s "I'm a bit sad to say it, but I think our time together is ending."
        "A chill travelled down my spine."
        $ domtrait = max(lover, fighter, crier, talker, joker, key=abs)
        if domtrait == 0:
            show strade surprised
            if meme:
                s "Holy shit."
                p "What!?"
                s question "You're perfectly balanced."
                p "What... does that mean?"
                s relaxed "Well, I'm not really supposed to say but..."
                s "Your personality stats are all zero."
                p "Um... rude?"
                s smile "It's pretty impressive actually!"
                s knowing "You must have put a lot of work into that."
                s laughing "Or gotten strangely lucky!"
                p "Oh... so, you're going to let me live?"
                s knowing "No."
            else:
                p "NO!"
                s apologetic "Oh [player_name]..."
                s thinking "You know, you've been a little hard to pin down."
                s laughing "Well, in one way, anyway."
                s thinking "I mean, it's been hard to get a 'read' on you."
                s question "Is that how people say it?"
                "I realized that my mouth was slightly open."
                "I was staring at him, dumbfounded."
                s thinking "Sometimes you're soft, sometimes you're hard."
                s "Sometimes you're quiet, sometimes you're loud."
                s smirk "Sometimes you're distant. Sometimes you're nice."
                s question "But who are you, really?"
            if achievement.has("ach_true_neutral") != True:
                $ persistent.ach_true_neutral = True
                $ achievement.grant("ach_true_neutral")
                $ renpy.notify("{image=diamond} Achievement Unlocked: TRUE NEUTRAL")
                init:
                    $ achievement.register("ach_true_neutral")
                    $ achievement.sync()
                    $ renpy.save_persistent()
                    if persistent.ach_true_neutral == True and achievement.has("ach_true_neutral") != True:
                        $ achievement.grant("ach_true_neutral")
                        $ achievement.register("ach_true_neutral")
                        $ achievement.sync()
            s -question "Who are you, [player_name]?"
            show strade question
            p "I'm..."
            s apologetic "You don't have to answer."
            s smile "I'm a very curious man."
            s apologetic "But some mysteries can't be solved."
            s knowing "It's time for me to move on."
        elif lover == domtrait:
            if lover >= 0:
                p "Wait! Strade, please!"
                p "I'll be good, I'll be so good- you can do anything..."
                p "Just let me stay with you! I want to live!"
                show strade apologetic
                if meme:
                    p "I wanna be with you..."
                    p "And make believe with you."
                    p "And live in harmony, harmony, oh love."
                else:
                    p "I... I want to live with you..."
                if liebchen:
                    s "Oh, mein liebchen."
                else:
                    s "Oh, [player_name]."
                s knowing "I know you do."
                s "I can tell you actually do like me..."
                s apologetic "That's just not enough."
            else:
                p "Wait! You can't!"
                "My jaw clenched."
                s apologetic "Oh... I know how much you hate me."
                if meme:
                    p "Noooooooo..... No wayyyyyy....."
                    s laughing "Haha!"
                    s knowing "I know, I know."
                    s "I did kidnap you and starve you and stab you and-"
                    p "Yeah, I was there."
                    s smirk "I have no regrets."
                    s smile "Now let's make one more hole!"
                else:
                    p "N-no... That's..."
                    s knowing "It's written all over your face."
                    s -knowing "It's understandable!"
                    s knowing "I'm not angry at you about that."
                s thinking "It's just that... it's not very interesting."
        elif fighter == domtrait:
            if fighter >= 0:
                show strade surprised
                play sound "audio/sfx_tape_pull.ogg"
                "I lunged, desperately trying to escape my restraints." with vpunchtiny
                s knowing "Ohhh, [player_name]."
                s "You're always ready for a fight."
                if meme:
                    s "If only this were more of a fighting game!"
                    s smirk "I'd fight you for hours."
                "Something about his gentle tone really pissed me off."
                play sound "audio/sfx_tape_pull.ogg"
                "I pulled again." with hpunchtiny
                s "I {i}do{/i} like your strong spirit."
                s bored "It just... isn't that interesting any more."
            else:
                "I couldn't help but cower away from him."
                "Is he saying what I think he's saying!?"
                s apologetic "Oh, sweet [player_name]."
                if meme:
                    s "You've been such a weenie."
                    s question "How do the young people say it now?"
                    s apologetic "You're my sopping wet little meow meow."
                else:
                    s "You're very cute when you're afraid."
                    s "I loved the way you trembled... Your big pretty eyes, so wide."
                s knowing "But."
                "Suddenly my lungs were empty and paralyzed."
                s bored "Well, it's just not that interesting."
                s "I need more than a frightened animal."
        elif crier == domtrait:
            if crier >= 0:
                "Tears were already welling at the corners of my sore eyes."
                show strade apologetic
                p "S-Strade... please, don't..."
                s cry "Oh, [player_name]..."
                if meme:
                    s "I love that you're somehow a crybaby and someone who would download a murder simulator."
                    s "You engage with your emotions in a very interesting way~"
                else:
                    "My chest was vacuum sealed. I jerked with silent sobs."
                    s "You're very pretty when you cry, you know."
                show strade sigh
                "He took some effort to compose himself as I continued to crumble."
                if meme:
                    s apologetic "It's just not interesting {i}enough{/i}."
                else:
                    s apologetic "It's just not interesting enough."
                s "You just fall apart..."
            else:
                "I stared at him, resolute, as my mind spun in circles."
                s thinking "How do I say this..?"
                s knowing "You're strong."
                s "Or maybe 'stoic' is the right word."
                if meme:
                    s thinking "But you know I'd really prefer to see you lose your shit."
                    s smirk "When I see someone lose all control..."
                    s "When they cry or scream, when they let it all out..."
                    s "It feels like I'm letting it out too."
                    s relaxed "I want to cry and scream with someone."
                    s thinking "You're cool when you keep your cool."
                    s apologetic "But, well, 'cool' isn't very interesting for me."
                else:
                    "My body was frozen but my thoughts just kept going faster and faster."
                    s apologetic "That's an admirable trait, but..."
                    s "Well, it's not very interesting for me, you see."
        elif talker == domtrait:
            if talker >= 0:
                show strade surprised
                p "Strade! Hold on a second, just a second-"
                show strade knowing
                if meme:
                    s "You-"
                    p "No no, just a second."
                    p "Hold on."
                    p "Just wait for a second?"
                    show strade bored
                    p "Wait! just wait for a sec!"
                    p "Okay, hold on."
                    s sigh "[player_name]."
                    p "WAIT!"
                    p "JUST HOLD ON."
                    p "Wait..... wait."
                    s knowing "No more."
                else:
                    p "You wanna torture me right? I can do that!"
                    p "I can bleed and scream and whatever you want-"
                    p "I'll be the best 'guest' you ever had!"
                    p "Just tell me what you want, and I'll-"
                    s sigh "[player_name]."
                    s knowing "I know. I know."
                    s "You've been so good at telling me everything."
                    s apologetic "It's just... not enough."
                    s bored "I need more than that."
            else:
                "I shrank against the pole."
                s apologetic "Look, [player_name]..."
                s "You're very quiet."
                if meme:
                    s bigsmile "So quiet I almost gutted you!"
                    s laughing "Bahaha!"
                else:
                    "I opened my mouth to reply."
                    show strade sigh
                    "But nothing came out."
                s apologetic "It's kind of admirable in a way."
                s bored "It's just... not very interesting for me."
        else:
            if joker >= 0:
                show strade smile
                p "I promise to write you after you let me go, heh! Heh..."
                s apologetic "Ahhh, [player_name]."
                if meme:
                    s knowing "I'm going to murder you now."
                    p "Figuratively! Right?"
                    s "..."
                    p "Like you're going to just kill me with your charm and jokes!"
                    s "..."
                    if sex:
                        p "You're going to cut a hole in my neck and fuck it, aren't you."
                    else:
                        p "You're going to cut a hole in my neck and drown me in my own blood, aren't you."
                    s smirk "Yeah."
                else:
                    s "You were always funny, if nothing else."
                    p "'Nothing else'!? Come on!"
                    p "Think of all the great times we had together!"
                    p "All the-"
                    "My breath hitched in my throat."
                    p "All the great times we're gonna... have."
                    s sigh "..."
                    s apologetic "We're not going to have any more great times."
            else:
                "I stared at him blankly, not fully processing."
                if meme:
                    s apologetic "I'm sorry to say this, but you've been very unfunny."
                    p "Ah-"
                    s "Being serious is pretty useful in the real world."
                    s smile "So you have that going for you!"
                    s apologetic "But I need a little more spice."
                    s "You need to pump the gas a little, you know?"
                    p "No, I don't know!"
                    s relaxed "Don't worry, you don't have to."
                else:
                    s apologetic "You've been interesting, in a way."
                    s thinking "Maybe a little quiet and serious."
                    s smile "Which can be a nice challenge..."
                    s apologetic "For a little while."
        p "Wait, but-"
        if strade_love <= 70:
            s bigsmile "You were so much fun!"
        else:
            s bigsmile "I loved having you here!"
            s smile "I really did like you a lot."
        s knowing "But..."
        s thinking "Well. I want to be honest with you."
        s "I've gotten a little... bored."
        "My mind was screaming."
        "He's gonna kill me! He's gonna {b}KILL{/b} me!"
        "Something inside me argued that the suffering will end."
        "But somehow, it was nothing compared to my body- my instincts- ready to fight for survival to the bitter end."
        s apologetic "Oh, I know you're scared."
        play sound "audio/sfx_tape_pull.ogg"
        "I pulled at the tape around my wrist, squeezing the flesh of my mangled hand painfully." with hpunchtiny
        "I strained and struggled."
        s smile "But at least we'll do something fun, okay?"
        s knife2 "I had a new idea that I want to try."
        "He brandished the same knife that I'd grown so accustomed to seeing."
        show strade badend with quickdissolve
        "He stepped over me and trapped my body between his knees."
        s "You need to do your part, too."
        s "I need you to try your best not to die right away, okay?"
        if meme:
            show red:
                alpha 0
                linear 2.0 alpha 1.0
            p "You can't tell me what to do."
            s "Hey-{w=0.5}{nw}"
            stop music fadeout 0.5
            stop ambient fadeout 0.5
            play audio "audio/sfx_cymbal_slide.ogg"
            play audio ["<silence 1.8>","audio/sfx_chain_winch.ogg"]
            play music death
            show deathdrip
            show deathdrip2
            s "Cut that out!{w=1.5}{nw}"
            p "x_x"
            hide deathdrip
            hide deathdrip2
            hide red
            show strade badend2
            play ambient basement fadein 0.5
            play music suspensestrade fadein 0.5
            s "Quit it!" with vpunch
        else:
            show strade badend2 with quickdissolve
            play sound "audio/sfx_shuffle.ogg"
            "He gripped my head tightly and forced it to stay still, even as I tried to pull away." with vpunchtiny
            if sex:
                "I struggled against his legs as he ground against my face."
        s "Stay... still..."
        "He pushed the knife point to the middle of my neck."
        $ stat_health -= 10
        $ stat_sanity -= 10
        show strade badend2:
            xalign 0.5
            yalign 0.0
            easein 0.2 zoom 1.2
        play sound "audio/sfx_knife_stab.ogg"
        play music torture2 fadeout 0.2 fadein 0.2
        "I screamed as he slid the blade into my throat."
        "My scream became a gurgle as blood rushed into my trachea."
        show basement:
            yalign 0.1
            xalign 0.5
            blur 30
        show pitchblack behind strade:
            alpha 0.5
        show strade badend3
        with quickdissolve
        play sound "audio/sfx_gore_wet.ogg"
        "He pulled the knife back out and held my neck for a moment."
        "Now I was just coughing, I couldn't scream anymore."
        $ stat_health -= 2
        $ stat_sanity -= 2
        play sound "audio/sfx_impact_soft.ogg"
        "He pushed a finger into the vertical slit he'd just made in my neck."
        s badend4 "That's good..."
        if sex:
            "To my horror, he pulled my head upward, exposing my bleeding neck as much as possible."
            show strade badend7 with quickdissolve
            play music torture3 fadeout 0.2 fadein 0.2
            "He hastily undid his zipper as I choked on my own blood."
            "Then he pushed the head of his cock against the wound."
            s "Come on..."
            "Pressure and agony paralyzed me as he started to push inside."
            $ stat_health -= 2
            show strade badend8
            "He moaned loudly as his shaft stretched the knife wound and slid into my throat."
            $ stat_health -= 10
            $ stat_sanity -= 10
            show fullscreensplatter one
            "My body started lurching violently as I gagged." with vpunchtiny
            "It pushed up into the back of my throat."
            show strade badend9:
                yalign 1.0
                easein_bounce 0.3 yalign 0.0 zoom 1.1
            show basement:
                xalign 0.5
                yalign 0.1
                easein_bounce 0.3 yalign 0.0 zoom 0.9
            "My chin was forced up against him."
            "He held my head tight and grunted as my involuntary lurching clamped my muscles around him."
            s "Ouagh... It works..."
            $ stat_health -= 10
            $ stat_sanity -= 10
            show fullscreensplatter two
            "He pulled out and slammed back in, forcing a gush of blood into my mouth." with vpunchtiny
            "I couldn't breathe at all."
            show strade badend10
            $ stat_health -= 5
            $ stat_sanity -= 5
            "He started to fuck my neck quickly and roughly." with vpunchtiny
            "I retched and twitched, but I couldn't escape his grip or the throbbing cock invading my throat."
            "The head kept sliding over the back of my tongue."
            "The lack of air and agony filled me with unbearable desperation to escape."
            "But I could feel myself getting weaker."
            $ stat_health -= 5
            $ stat_sanity -= 5
            "He was pumping furiously now, seemingly trying to go as fast as possible." with vpunchtiny
            "I couldn't force any air past him, or cough the gathering blood out of my lungs."
            "Blood, spit, and precum started oozing out of my mouth."
            "I wasn't fighting him anymore. I couldn't."
            "He pushed the top of my head back, exposing my open mouth."
            "The sight of his own bloody cock emerging from my throat sent him over the edge."
            show strade badend11:
                yalign 0.0
                easein 0.2 zoom 1.1
            show fullscreensplatter three
            "He slammed himself inside and groaned." with vpunchtiny
            "I felt his cum pump out against the top of my mouth and the back of my teeth."
            show strade badend9:
                easein_expo 0.5 zoom 1.0 yalign 1.0
            show basement:
                xalign 0.5
                yalign 0.0
                easein_expo 0.5 zoom 1.0
            show red:
                alpha 0
                linear 1.0 alpha 1.0
            $ stat_health -= 100
            $ stat_sanity -= 100
            "He let my head fall forward, and it slid out of my mouth."
            "I couldn't see anymore."
            scene red
            "I never even felt him pull out."
            pause 1.0
        else:
            show strade badend3
            play music torture3 fadeout 0.2 fadein 0.2
            "His finger kept pushing deeper, until it entered my throat from the outside."
            "I started choking as his finger invaded my flesh and blood poured from the wound."
            s badend4 "How about a little more~?"
            show strade badend3
            "A scream turned into a gag as he pushed a second finger through the slit."
            $ stat_health -= 10
            $ stat_sanity -= 10
            show fullscreensplatter one
            "I lurched violently, but he held me in place." with vpunchtiny
            s badend5 "Ahhh... I can feel it when you gag..."
            $ stat_health -= 2
            "He forced a third finger in, stretching and tearing the hole wider." with vpunchtiny
            "A gush of blood came up in my mouth as more kept trickling into my lungs and stomach."
            "I was drowning."
            $ stat_health -= 10
            $ stat_sanity -= 10
            show fullscreensplatter two
            "I was desperate to escape the pain, desperate to get air." with vpunchtiny
            "But I couldn't."
            "He played with and massaged the inside of my throat as my vision started to waver."
            "My muscles weren't fighting him anymore."
            "He stopped holding my head and shoved fingers from his other hand into my mouth."
            "I didn't even have the strength to bite."
            $ stat_health -= 100
            $ stat_sanity -= 100
            show strade badend6:
                yalign 0.0
                easein 0.2 zoom 1.1
            show basement:
                xalign 0.5
                yalign 0.1
                easein 0.2 zoom 0.9
            show fullscreensplatter three
            "Blood and spit drooled from my lips as he shoved his fingers deeper." with vpunchtiny
            "I started to feel like I was soft... like clay or dough."
            "All his fingers pushed into me."
            "All inside me, changing my shape."
            "Destroying me."
            scene red with dissolve
            "My mouth fell open as my world started to go dark."
            "My consciousness quietly slipped away as my body was pulled apart."
            pause 1.0
        if achievement.has("ach_sorry") != True:
            $ persistent.ach_sorry = True
            $ achievement.grant("ach_sorry")
            $ renpy.notify("{image=diamond} Achievement Unlocked: SORRY")
            init:
                $ achievement.register("ach_sorry")
                $ achievement.sync()
                $ renpy.save_persistent()
                if persistent.ach_sorry == True and achievement.has("ach_sorry") != True:
                    $ achievement.grant("ach_sorry")
                    $ achievement.register("ach_sorry")
                    $ achievement.sync()
        stop music fadeout 0.5
        stop ambient fadeout 0.5
        $ deathmessage = "He gave you a new hole"
        $ persistent.endings.add("He gave you a new hole")
        $ persistent.deathcounter += 1
        $ persistent.deathtokens += 1
        $ renpy.save_persistent()
        jump death
label combustion:

    play music suspensenight if_changed fadeout 0.2 fadein 0.2
    if specialcombustion:
        s night combustion wistful "Good job, Ren."
        r "..."
        camera:
            linear 0.25 blur 30
            linear 3.0 blur 0
        play sound "audio/sfx_rummage.ogg"
        "I could hear him begin to rummage through cabinets."
        if ren_love > 1:
            r worried "Are you going to kill [player_name]?"
        else:
            r cold "You're going to kill [player_name]... aren't you?"
        scene basement dark:
            yalign 1.0
            easeout 0.5 yalign 0.8
        pause 0.5
        show objects with quickdissolve
        "I watched him place a collection of objects on the floor."
        show objects next with quickdissolve
        play sound "audio/sfx_tape.ogg"
        "He lifted my wrists and started taping them in front of me." with hpunchtiny
        play sound "audio/sfx_tape_pull.ogg"
        "He ignored Ren as he pulled the tape as tight as he possibly could, cutting off my circulation."
        if fighter > 2:
            play sound "audio/sfx_tape.ogg"
            "I tried to pull my wrists apart, and he responded by mercilessly twisting the tape and pulling it even tighter."
        else:
            "I whimpered at the sting of the cruelly tightened tape."
        "The message was clear. This was payback."
        if brokenleg:
            $ stat_health -= 1
        play sound "audio/sfx_tape_pull.ogg"
        "He pulled out more tape, bent down, and taped around my thighs and calves." with hpunchtiny
        if brokenleg:
            $ stat_sanity -= 5
            "I cried out in pain as he wrenched tape around my freshly rebroken leg."
        "I was bound into a kneeling position, completely unable to move."
        "Cold sweat trickled down my back."
    else:
        "I didn’t have the strength to fight anymore."
        "And I knew, in my current state, I didn’t stand a chance against him anyway."
        camera:
            linear 0.25 blur 30
            linear 3.0 blur 0
        play sound "audio/sfx_rummage.ogg"
        "I stared at the floor listlessly as he rummaged in his cabinets."
        show objects with quickdissolve
        "Soon, he returned to me with duct tape, a handful of other items, and a jug of liquid."
        show objects next with quickdissolve
        play sound "audio/sfx_tape.ogg"
        "He lifted my wrists and taped them together in front of me." with hpunchtiny
        "No pole this time."
        camera:
            linear 0.25 blur 30
            linear 3.0 blur 0
        play sound "audio/sfx_tape_pull.ogg"
        "He pulled out more tape, bent down, and taped around my thighs and calves." with hpunchtiny
        if brokenleg:
            "My barely set broken leg throbbed in agony."
            "I was bound into a kneeling position."
        else:
            "Binding me in a forced kneeling position."
        "Even with all this, it was his silence that bothered me most."
        "He’d never been so quiet before."
        if talker > 4:
            p "Strade?"
    hide objects with quickdissolve
    show basement dark:
        easein 0.25 yalign 0.3
    pause 0.25
    if specialcombustion:
        show strade specialcigar1 with quickdissolve
    else:
        show strade cigar1 with quickdissolve
    "From his small collection of objects, he pulled out a cigar."
    "The silence stretched wider and wider as he used a knife to cut the tip."
    if specialcombustion:
        show strade specialcigar2
        s "..."
        s specialcigar2 talk "Yes, Ren."
        $ stat_love -= 100
        s "I'm going to kill [player_name]."
        show strade specialcigar2
        if ren_love > 4:
            r worried "Please... D-don..."
            s specialcigar2 talk "Are you sure you want to finish that sentence?"
            r miserable "..."
        elif ren_love < 0:
            r cold "..."
        else:
            r worried "..."
        play sound "audio/sfx_shuffle.ogg"
        "I heard Ren shuffling towards the base of the staircase."
    else:
        if talker > 4:
            p "Strade, hey... come on-"
        show strade cigar2
        "Then, right before he seemed to be about to light it, he stopped."
    hide strade with quickdissolve
    show basement dark:
        yalign 0.3
        easein 0.25 zoom 1.25
    show bar_stomp_1 at bar_combustion_1_transform
    show bar_stomp_2 at bar_combustion_2_transform
    if specialcombustion:
        show strade specialcigar3 with quickdissolve
        "He set the cigar down without lighting it."
        s specialcigar3 talk1 "You're not going anywhere."
        "I heard Ren freeze."
        s specialcigar3 talk2 "I wonder how [player_name] got those ties, and that knife."
        s specialcigar3 talk3 "You wouldn't happen to know anything about that, would you Ren?"
        r scared "..."
        s specialcigar3 talk1 "You can stay right here."
        if achievement.has("ach_ren_watch") != True:
            $ persistent.ach_ren_watch = True
            $ achievement.grant("ach_ren_watch")
            $ renpy.notify("{image=diamond} Achievement Unlocked: REN WATCH")
            init:
                $ achievement.register("ach_ren_watch")
                $ achievement.sync()
                $ renpy.save_persistent()
                if persistent.ach_ren_watch == True and achievement.has("ach_ren_watch") != True:
                    $ achievement.grant("ach_ren_watch")
                    $ achievement.register("ach_ren_watch")
                    $ achievement.sync()
        s "And you can watch."
        r miserable "Okay..."
        if talker > 2:
            show strade specialcigar3 notalk
            p "Please! Strade, I'm sorry!!!"
            p "I was just scared, I wasn't gonna kill you!"
            p "I won't ever-"
            s specialcigar6 "That's enough from you."
        else:
            show strade specialcigar3 notalk
            "As much as I wanted to stay quiet, a miserable groan of pain and fear escaped me."
            s specialcigar6 "Let's get started."
    else:
        show strade cigar3 with quickdissolve
        "And he set the cigar down."
        s cigar4 "So."
        "The word spread through the silence like a crack on dark glass."
        s cigar5 "I really loved our time together."
        s cigar6 "I feel like I really got to know you."
        "I pulled at the tape, finding no give at all." with hpunchtiny
        s "And I want you to know I’ll never forget you."
        "Fear coursed through my body like shockwaves."
        "None of his threats or cruel jokes ever felt like this."
        "This was a goodbye."
        s cigar5 "But don’t worry~"
    "{nw}"
    hide bar_stomp_1
    hide bar_stomp_2
    hide strade with quickdissolve
    show basement dark:
        yalign 0.3
        easein 0.25 zoom 1 yalign 0.4
    pause 0.25
    play music torturenight1 fadeout 0.2 fadein 0.2
    if specialcombustion:
        show strade ringgag special with quickdissolve
        "He approached me with a ring gag."
    else:
        show strade ringgag with quickdissolve
        "He approached me with a collar."
        "No- it was a gag."
        s "I’m gonna make our last time really special."
    if meme and sandwich_fridge:
        p "Is this because I ate your sandwich?"
        s "No."
        s "..."
        s "A little bit."
    hide strade with quickdissolve
    show basement dark:
        easein_bounce 0.5 yalign 0.8
    show objects jug:
        zoom 1.2
        yoffset 500
        easein_bounce 0.5 yoffset 0 zoom 1.0
    play sound "audio/sfx_clothing_short.ogg"
    "He pulled it around my head, forced the metal ring between my jaws, and fastened it."
    "My mouth was pried wide open."
    hide objects jug with quickdissolve
    "He picked up the jug."
    "I tried to protest, but of course all I could manage was-"
    show basement dark:
        easein 0.4 yalign 0.5
    p "Aaa-aaah!"
    "While my participation seemed to please him, it didn’t stop him."
    "He twisted the cap from the jug and tilted it over me."
    show basement dark:
        easein 0.1 yalign 0.8
    play sound "audio/sfx_gas.ogg"
    "I ducked as liquid oozed over my head."
    if specialcombustion:
        s night cold special "No, you don't."
        s night sadistic special "You're going to swallow it."
    else:
        s night question "No, no, come on."
        s night sadistic "Don’t be like that."
    "He stepped behind me and gripped the back of the ring gag." with vpunchtiny
    show basement dark:
        yalign 0.8
        easein_bounce 0.25 yalign 0.0
    if specialcombustion:
        show strade gaspour1 special:
            yoffset -720
            easein_bounce 0.25 yoffset -100
    else:
        show strade gaspour1:
            yoffset -720
            easein_bounce 0.25 yoffset -100
    play music torturenight2 fadeout 0.2 fadein 0.2
    "He pulled down, forcing me to look straight up."
    if specialcombustion:
        show strade gaspour2 special with quickdissolve
    else:
        show strade gaspour2 with quickdissolve
    play sound "audio/sfx_gas2.ogg"
    "Then he poured again, this time into my open mouth."
    camera:
        linear 0.5 blur 50
    "I coughed and gagged on the thick, slippery liquid." with vpunchtiny
    "It poured from my mouth all over my body, coating my torso, arms, and legs."
    show basement dark:
        easein_expo 0.25 yalign 0.8
    camera:
        linear 1.0 blur 0
    if specialcombustion:
        show strade gaspour1 special:
            easein_expo 0.25 yoffset -750
    else:
        show strade gaspour1:
            easein_expo 0.25 yoffset -750
    pause 0.25
    play sound "audio/sfx_drip.ogg"
    "Finally, he released my head and I curled forward, retching, as the contents of my mouth spilled into my lap." with vpunchtiny
    hide strade
    "With the way it tasted and smelled, and the way it coated my body, I could pretty safely assume what it was."
    "Oil."
    if fighter > 4:
        "I twisted in my bonds and tried in vain to bite through the gag."
    elif crier > 3:
        "I didn't know when I started crying, but I could taste my tears mixed in with it."
    else:
        pass
    if sex:
        "I barely managed to catch my breath."
        show basement dark:
            easein 0.25 yalign 0.2
        pause 0.25
        if specialcombustion:
            show strade combustion noncon calm special:
                yalign 0.0
        else:
            show strade combustion noncon calm:
                yalign 0.0
        with quickdissolve
        play music torturenight3 fadeout 0.2 fadein 0.2
        "But he was already shoving himself up to my face."
        if meme:
            play sound "audio/sfx_meme_boing2.ogg"
        if sexcg:
            show basement dark:
                easein 0.25 yalign 0.5
            show strade combustion noncon calm:
                easein 0.25 yalign 1.0
        "He pulled his boxers down."
        if meme:
            p "Gross!"
            s "Ah! Danke!"
            p "Wha-"
        if specialcombustion:
            s "You can choke."
        else:
            s "I have to use you one more time..."
        "His voice was already heavy and breathy."
        if specialcombustion:
            if ren_love > 2:
                r disgust "Wait- You're not going to-"
                show basement dark:
                    easein_bounce 0.25 yalign 0.2
                show strade combustion noncon special:
                    easein_bounce 0.25 yalign 0.0
                s combustion noncon special "Don't play dumb, Ren."
                r miserable "..."
            else:
                show basement dark:
                    easein_bounce 0.25 yalign 0.2
                show strade combustion noncon special:
                    easein_bounce 0.25 yalign 0.0
            show strade combustion noncon calm special
            "His fingers tightened on my head." with hpunchtiny
        else:
            show basement dark:
                easein_bounce 0.25 yalign 0.2
            show strade combustion noncon surprised:
                easein_bounce 0.25 yalign 0.0
            "I yelled and shook my head, and for a moment the oil helped me escape his grip." with hpunch
            show strade combustion noncon
            "But his fingers tightened and soon my face was still." with hpunchtiny
        "He didn’t waste any time."
        show basement dark:
            easein 0.1 yalign 0.22
        if specialcombustion:
            show strade combustion noncon special:
                easein 0.1 yalign 0.1
        else:
            show strade combustion noncon:
                easein 0.1 yalign 0.1
        "The head slid over my tongue and easily into my throat." with vpunchtiny
        "The ring gag and oil robbed me of any resistance I might have mustered."
        if specialcombustion:
            show strade combustion noncon moan special
        else:
            show strade combustion noncon moan
        "He groaned and pumped into my mouth." with vpunchtiny
        "The oil's lubrication replaced pain with an upsetting accuracy of sensation instead."
        "I could feel every ridge, the texture of his skin."
        "Even his beating heart."
        show basement dark:
            easein 0.1 yalign 0.2
        if specialcombustion:
            show strade combustion noncon special:
                easein 0.1 yalign 0.0
        else:
            show strade combustion noncon:
                easein 0.1 yalign 0.0
        "He pulled out and let the tip of his cock linger on my tongue as I caught my breath."
        "I could feel him shudder in pleasure."
        show basement dark:
            easein 0.1 yalign 0.22
        if specialcombustion:
            show strade combustion noncon moan special:
                easein 0.1 yalign 0.1
        else:
            show strade combustion noncon moan:
                easein 0.1 yalign 0.1
        "Then, before I managed to get quite enough air, he pushed all the way in again."
        camera:
            linear 0.5 blur 30
            linear 2.0 blur 0
        "My throat stretched and took him entirely, as if he was welcomed."
        "While the rest of my body shivered and twitched."
        if specialcombustion:
            show strade combustion noncon special
        else:
            show strade combustion noncon
        "Soon he was bucking against me carelessly." with vpunchtiny
        "His skin and hair crushing against my lips."
        "And the sound of wet slapping as an undercurrent to his moans."
        "I lurched as I felt his head push against the back of my throat, over and over."
        show basement dark:
            easein 0.1 yalign 0.2
        if specialcombustion:
            show strade combustion noncon special:
                easein 0.1 yalign 0.0
            "He used me viciously, but he did pull out halfway every now and then."
        else:
            show strade combustion noncon:
                easein 0.1 yalign 0.0
            "He used me, just as he said he would, but he did pull out halfway every now and then."
        "Just to let me breathe."
        show basement dark:
            easein 0.1 yalign 0.22
        if specialcombustion:
            show strade combustion noncon moan2 special:
                easein 0.1 yalign 0.1
        else:
            show strade combustion noncon moan2:
                easein 0.1 yalign 0.1
        "But I knew it wasn't courtesy."
        "The blood running from my lips being smashed into the ring gag told me that." with vpunchtiny
        "He wanted me to stay awake."
        show black with eyedissolve_close
        "I squeezed my eyes shut, trying not to think of what was coming next."
        "But one last, deep thrust into my mouth told me my time was almost up." with vpunchtiny
        if specialcombustion:
            show strade combustion noncon cum special
        else:
            show strade combustion noncon cum
        hide black with eyedissolve_open
        "The base of his shaft pulsed against my tongue as hot cum shot down my throat."
        camera:
            linear 0.5 blur 30
            linear 2.0 blur 0
        "His nails dug into my head, and my stomach flipped at the violation."
        "But I was used to this now."
        "It didn't overshadow my fear."
        if sexcg:
            show basement dark:
                easein 0.5 yalign 0.5
            show strade combustion noncon cum:
                easein 0.5 yalign 1.0
        "As he pulled his still-hard cock out of my mouth slowly,"
        hide strade with quickdissolve
        "As he stuffed himself back into his underwear,"
        "As spit and cum dripped from my aching open mouth,"
        play music torturenight2 fadeout 0.5 fadein 0.5
        "I knew what was next was worse."
    show basement dark:
        easein 1.0 yalign 1.0
    "I curled in on myself as small as my forced kneeling position would allow."
    show basement dark:
        easein 0.2 yalign 0.5 xalign 0.555 zoom 1.85
    pause 0.15
    if specialcombustion:
        show strade combustion lean1 special with dissolve
        "He let out a long, low breath before taking his cigar again."
        s "It wasn't all bad, I guess."
        if meme:
            play sound "audio/sfx_lighter.ogg"
            "A flick of a lighter."
            play sound "audio/sfx_lighter.ogg"
            s combustion annoyed special "..."
            s "Damn it."
            play sound "audio/sfx_lighter.ogg"
            s "Cheap ass lighter..."
            s "Come on..."
            play sound "audio/sfx_lighter.ogg"
            show strade combustion lean2 special with quickdissolve
            s "There we go!"
        else:
            show strade combustion lean2 special with quickdissolve
            play sound "audio/sfx_lighter.ogg"
            "A flick of a lighter."
        s "You were still fun."
    else:
        show strade combustion lean1 with dissolve
        "He let out a long, contented sigh and turned back to me, cigar once again in hand."
        s "Perfect."
        if meme:
            play sound "audio/sfx_lighter.ogg"
            "A flick of a lighter."
            play sound "audio/sfx_lighter.ogg"
            s combustion annoyed "..."
            s "Damn it."
            play sound "audio/sfx_lighter.ogg"
            s "Cheap ass lighter..."
            s "Come on..."
            play sound "audio/sfx_lighter.ogg"
            show strade combustion lean2 with quickdissolve
            s "There we go!"
        else:
            show strade combustion lean2 with quickdissolve
            play sound "audio/sfx_lighter.ogg"
            "A flick of a lighter."
        s "You were absolutely perfect."
    "The end of his cigar glowed with the promise of Hell."
    hide strade with quickdissolve
    show basement dark:
        yalign 0.5 xalign 0.555 zoom 1.85
        easein 0.2 zoom 1.6
    pause 0.1
    if specialcombustion:
        show strade combustion smoke1 special with quickdissolve
    else:
        show strade combustion smoke1 with quickdissolve
    "He blew an eye-watering cloud over my whimpering face."
    "I knew by now that screaming and begging were useless, even without this gag."
    if specialcombustion:
        s "Goodbye, [player_name]."
        "{nw}"
        show strade combustion smoke2 special with quickdissolve
    else:
        "{nw}"
        s "War schön mit uns beiden."
        show strade combustion smoke2 with quickdissolve
    play sound "audio/sfx_sizzle.ogg"
    "In one smooth, ceremonial motion, he pressed the burning end of his cigar into my exposed tongue."
    "I cried out around it as it burned my tongue-"
    "But then tendrils of flame erupted from my mouth, snaking over my body, carried by the oil."
    play sound "audio/sfx_fire_whoosh.ogg"
    show red behind strade:
        alpha 0
        linear 0.1 alpha 0.5
        linear 0.5 alpha 0.0
    play music submenu fadeout 0.5 fadein 0.5
    "For one dazzling moment, the world was all warmth and dancing light."
    hide strade with quickdissolve
    show basement dark:
        easein 0.1 yalign 0.4
    pause 0.1
    show red:
        linear 1.0 alpha 0.0
    if specialcombustion:
        if meme:
            show strade combustion lean3 special meme with quickdissolve
        else:
            show strade combustion lean3 special with quickdissolve
    else:
        if meme:
            show strade combustion lean3 meme with quickdissolve
        else:
            show strade combustion lean3 with quickdissolve
    play ambient "audio/ambient_fire.ogg" fadeout 0.2 fadein 1.0
    "Then, it was pain."
    $ stat_health -= 50
    $ stat_sanity -= 50
    "I screamed in earnest as my skin began to burn."
    $ stat_health -= 50
    $ stat_sanity -= 50
    if specialcombustion:
        if meme:
            show strade combustion lean3 special end meme as burn2:
                alpha 0.0
                linear 3.0 alpha 1.0
        else:
            show strade combustion lean3 special end as burn2:
                alpha 0.0
                linear 3.0 alpha 1.0
    else:
        if meme:
            show strade combustion lean3 end meme as burn2:
                alpha 0.0
                linear 3.0 alpha 1.0
        else:
            show strade combustion lean3 end as burn2:
                alpha 0.0
                linear 3.0 alpha 1.0
    "Flame and agony consumed my body, and I screamed until I couldn't."
    if specialcombustion:
        "I could hear Ren coughing."
        "And I knew he was watching me, breathing in the smoke."
        "Just watching me burn."
    else:
        "The last thing I saw was him watching me, breathing in the smoke from my body and his cigar."
        "Watching me burn."
    if meme:
        show green as green2:
            alpha 0
            linear 0.5 alpha 1.0
    else:
        show red as red2:
            alpha 0
            linear 0.5 alpha 1.0
    "My flesh burned long after my eyes stopped seeing."
    stop music fadeout 0.5
    stop ambient fadeout 0.5
    "Until finally, mercifully, my world went dark."
    $ deathmessage = "He lit you up"
    $ persistent.endings.add("He lit you up")
    $ persistent.deathcounter += 1
    $ persistent.deathtokens += 1
    $ renpy.save_persistent()
    jump death
label healthsanitydeath:
    if health <= 0:
        jump healthdeath
    else:
        jump sanitydeath
label healthdeath:
    camera:
        linear 1.0 blur 50
    play music submenu fadeout 0.5 fadein 1.0
    "I was too weak to move, but my heart was racing."
    "Something was wrong. I could feel it."
    scene black with eyedissolve_close
    pause 0.5
    scene basement:
        yalign 1.0
    with eyedissolve_open
    camera:
        linear 1.0 blur 0
    p "Nnn..."
    s shocked "What's wrong?"
    if meme:
        p "Shrade..."
        p "*cough* Come on man..."
        p "You stabbed me."
        camera:
            linear 0.5 blur 30
            linear 3.0 blur 0
        s worried "[player_name]?"
        show basement:
            easein_expo 0.4 yalign 0.3
        pause 0.4
        show strade headhold with quickdissolve
        s "Buddy, what is it?"
        p "You kidnapped me and poked holes in me until all my blood came out."
        s headhold2 "But-"
        p "Ourgh..."
        p "Strade, you threw me around and starved me and cut my skin apart."
        show strade headhold3
        s "But how!?"
        p "Strade..."
        camera:
            linear 0.5 blur 30
            linear 2.0 blur 0
        p "Strade, you dumb motherfucker..."
        s headhold4 "Are you passing out!?"
        show strade headhold3
        play sound "audio/sfx_shuffle.ogg"
        "He shook me like I owed him money." with hpunch
        s "No! How could anyone have predicted this!?" with vpunchtiny
        camera:
            linear 5.0 blur 30
        p "I'm dying to death."
        s headhold6 "I wanted to do more stuff!"
        s "[player_name]!!!"
        p "Strade..."
        camera:
            linear 0.25 blur 0
        scene black with eyedissolve_close
        hide strade
        s scream "What is it!?"
        p "..."
        p "....."
        p "Bitch."
    else:
        "I tried to move my fingers."
        "They felt cold."
        "After managing a slight twitch, I couldn't move even my smallest finger anymore."
        "I can't move!"
        camera:
            linear 0.5 blur 30
            linear 3.0 blur 0
        "I felt something dull and far away, like panic, but muted."
        s worried "[player_name]?"
        show basement:
            easein_expo 0.4 yalign 0.3
        pause 0.4
        show strade headhold with quickdissolve
        "I felt his hands lift and cradle my face."
        s headhold2 "Answer me."
        show strade headhold3
        "My lips no longer answered the commands of my mind."
        camera:
            linear 0.5 blur 30
            linear 2.0 blur 0
        "Not even my eyelids obeyed."
        s headhold4 "Are you passing out? Hey!"
        show strade headhold3
        play sound "audio/sfx_shuffle.ogg"
        "He shook my face." with hpunch
        if strade_love > 70:
            s headhold6 "You're just passing out, right!?" with vpunchtiny
            s "You have to be, we're not finished yet!"
        else:
            s headhold5 "Ugh, not again..."
        "My mind was screaming."
        camera:
            linear 5.0 blur 30
        "A sense like fear crept through my body."
        "Expanding like a dark flower."
        "But it wasn't fear. It was like nothing I ever felt."
        camera:
            linear 0.25 blur 0
        scene black with eyedissolve_close
        "It was a bit like falling, only there wasn't any direction."
        "It was as though nothing surrounded me. Not even darkness."
        "A void and absence I had no context for."
    scene red with dissolve
    stop music fadeout 1.0
    stop ambient fadeout 1.0
    if not meme:
        "It consumed me."
    $ deathmessage = "Your life bled out"
    $ persistent.endings.add("Your life bled out")
    $ persistent.deathcounter += 1
    $ persistent.deathtokens += 1
    $ renpy.save_persistent()
    jump death
label alternatehealthdeath:
    "I thought I heard Strade shouting, somewhere."
    "Yelling over my broken body."
    "I expected another swell in the cacophany of pain."
    "But... it didn't come."
    "His voice and the suffering it always seemed to carry started to fade."
    stop music fadeout 1.0
    stop ambient fadeout 1.0
    scene red with dissolve
    "Then, I left all the noise behind."
    $ deathmessage = "Your life bled out"
    $ persistent.endings.add("Your life bled out")
    $ persistent.deathcounter += 1
    $ persistent.deathtokens += 1
    $ renpy.save_persistent()
    jump death
label renstradehealthdeath:
    scene black with vpunchtiny
    pause 1.5
    r scared down "... [player_name]?"
    if meme:
        p "*cough*"
        s night surprise "!!!"
        r "Wait! Don't die!!!"
        s night question "Nice going, killer."
        r disgust "I didn't!!!"
        s "Look at all that blood. You really beefed it."
        r scared "I didn't mean to! I wasn't gonna!"
        s night warm "And [player_name] had such a promising future..."
        r upset "IT WASN'T MY FAULT!"
        s night concentrate "If only you hadn't gone sicko mode..."
        r "AAAAH!"
        s night question "Okay, okay, I'm just teasing."
        s night warm "Sorry Ren. I know you didn't do much."
        s "I'll clean everything up. You going to be okay, buddy?"
        r disgust "Uh..."
        p "Hey, I'm literally dying here."
        "Strade reached down and gently closed my eyes with his palm."
        s night "We'll order some of those soup dumplings you like, eh?"
        r worried "..."
        "I drifted away into the darkness."
        "The darkness with no goddamn dumplings."
    else:
        "I thought I heard two sets of footsteps."
        "I expected another swell in the cacophany of pain."
        "But... it didn't come."
        "I heard them talking, but I couldn't make out the words through the static."
        "Strade sounded angry."
        "Ren was scared."
        "Their voices seemed to blend together."
    stop music fadeout 1.0
    stop ambient fadeout 1.0
    scene red with dissolve
    if achievement.has("ach_rens_little_oopsie") != True:
        $ persistent.ach_rens_little_oopsie = True
        $ achievement.grant("ach_rens_little_oopsie")
        $ renpy.notify("{image=diamond} Achievement Unlocked: REN'S LITTLE OOPSIE")
        init:
            $ achievement.register("ach_rens_little_oopsie")
            $ achievement.sync()
            $ renpy.save_persistent()
            if persistent.ach_rens_little_oopsie == True and achievement.has("ach_rens_little_oopsie") != True:
                $ achievement.grant("ach_rens_little_oopsie")
                $ achievement.register("ach_rens_little_oopsie")
                $ achievement.sync()
    if not meme:
        "Then, I left all the noise behind."
    $ deathmessage = "Your life bled out"
    $ persistent.endings.add("Your life bled out")
    $ persistent.deathcounter += 1
    $ persistent.deathtokens += 1
    $ renpy.save_persistent()
    jump death
label nightsanitydeath:
    scene basement:
        yalign 1.0
        easeout 1.0 yalign 0.5
    play ambient basement fadein 0.5
    play music suspense fadein 0.5
    "When I woke up, the lights were on."
    "I didn't know how long I'd passed out for."
    "But I didn't feel rested at all."
label sanitydeath:
    camera:
        linear 0.5 blur 0
    play ambient basement if_changed fadein 0.5
    play music suspense if_changed fadein 0.5
    "I felt myself twitching."
    "My skin was crawling."
    "The constant pain and lack of sleep was overwhelming me."
    "I twisted my body."
    scene black with eyedissolve_close
    s unhinged "What's wrong, buddy?"
    "I couldn't seem to control myself."
    "I ground my teeth together."
    camera:
        linear 0.5 blur 30
    "The noise in my head and the pain..."
    "Always, the pain."
    camera:
        linear 1.0 blur 0
    scene basement:
        yalign 1.0
        easein 1.0 yalign 0.4
    with eyedissolve_open
    show strade close2 question:
        yalign 1.0
        easein 0.8 yalign 0.0
    with quickdissolve
    s "[player_name]?"
    "I answered him with a choked wail."
    p "JUST-"
    show strade close2 surprised
    play music torture1 fadeout 0.2 fadein 0.2
    p "JUST FUCKING KILL ME ALREADY!" with vpunchtiny
    "Whatever frayed thread had been holding me together had finally broken."
    show strade close2 worried
    play sound "audio/sfx_impact_pole_heavy.ogg"
    "I banged my head into the pole behind me and screamed." with vpunchhard
    p "I'LL DO IT MYSELF!"
    p "HOW ABOUT THAT?" with vpunch
    play sound "audio/sfx_impact_pole.ogg"
    "I started slamming my head repeatedly." with vpunchhard
    show strade headhold3
    show basement:
        easein 0.2 yalign 0.3
    "His hands shot out and grabbed my head." with hpunchtiny
    s headhold4 "Stop!"
    "I twisted and yelled in his grasp."
    s headhold7 "STOP IT!" with vpunchtiny
    "He gripped my head tightly."
    play sound "audio/sfx_ears_ring.ogg"
    "My ears were ringing."
    show strade headhold3
    "I started laughing in his face."
    if strade_love > 7:
        s headhold4 "Ah..."
        s "I... wanted more."
        s headhold3 "But I can't keep you like this."
    else:
        s headhold8 "Okay."
        s "I see... you're done."
    "He sighed while holding me still."
    s "I have something for you."
    s headhold5 "It will make you feel better."
    hide strade with quickdissolve
    show basement:
        easein 0.5 yalign 0.6
        easeout 0.1 yalign 0.2
        easein_bounce 0.1 yalign 0.3
    play sound "audio/sfx_impact_pole_heavy.ogg"
    "As soon as he let go, I started banging my head on the pole again."
    show basement:
        easein 0.2 yalign 0.5
    pause 0.2
    if meme:
        show strade turnedaround meme with quickdissolve
    else:
        show strade turnedaround with quickdissolve
    "He stood up and dug through a cabinet."
    s "Stop banging!"

    s "{size=15}Wo ist die...{/size}"
    s "There!"
    "{nw}"
    hide strade with quickdissolve
    show basement:
        easein 0.2 yalign 0.4
    pause 0.2
    show strade close syringe with quickdissolve
    "He returned and grabbed my head, holding up a tiny syringe."
    show strade close syringe2
    play sound "audio/sfx_impact_soft.ogg"
    "Before I could even register what was happening, he stabbed it in and pushed the contents into my veins." with vpunchtiny
    p "WHAT THE FUCK!?"
    camera:
        linear 0.2 blur 30
        linear 0.5 blur 0
    show black:
        alpha 0.0
        linear 10.0 alpha 0.5
    play music submenu fadeout 3.0 fadein 1.0
    p "WHAT IS... is..."
    s "It's just to calm you down."
    s syringe3 "Relax."
    "The screaming grinding glass in my head started to turn to fog."
    "My muscles slacked."
    s annoyed "I don't like using that."
    camera:
        linear 0.2 blur 30
        linear 0.5 blur 0
    "His words blended into the grey nothingness."
    show strade close serious
    "I felt something petting my head."
    s "When you wake up, we'll finish this."
    s close sadistic "Just like you wanted."
    stop music fadeout 0.5
    stop ambient fadeout 0.5
    camera:
        linear 0.5 blur 50
    scene black with eyedissolve_close
    show pitchblack onlayer screens zorder 200 with quickdissolve
    if meme:
        hide pitchblack onlayer screens with quickdissolve
        s weld "Do you see me now?"
        s "Yeah. Yeah."
        s "No, I didn't."
        s "Can you hear me?"
        p "Hrghm?"
        s "Yeah I can hear, but the sound isn't working for everyone."
        s "Are you getting an echo?"
        s "Test. Testing."
        s "Oh, just refresh it then."
        s "Can the rest of you tell him to refresh?"
        s "I know it's working on my end."
        s "PuckerProlapse says it's working."
        s "Did you refresh it?"
        s "Look, it's working for everyone else."
        s "I'm not dropping any frames, it has to be your internet."
        s "Did you refresh it yet?"
        s "Well yeah, I know he can't hear."
        s "That's the-"
        s "Yeah? It's working now?"
        s "No, it's working for everyone else."
        s "Look- It's hot in this helmet, let's just get started."
    else:
        pause 2.0
        hide pitchblack onlayer screens with quickdissolve
    scene basement filming
    with eyedissolve_open
    $ stat_sanity += 10
    camera:
        linear 2.0 blur 0
    play ambient basement fadein 0.5
    play music suspense fadein 0.5
    "The world started to come back into focus."
    "I didn't feel like I'd been sleeping, but I certainly wasn't awake either."
    "The air was warm."
    "I spent the next several minutes trying to regain control of my body."
    show basement filming:
        xalign 0.5
        easein 0.4 xalign 0.3
    pause 0.5
    show basement filming:
        easein 0.6 xalign 0.7
    pause 0.7
    show basement filming:
        easein 0.3 xalign 0.5
    "And looking for him."
    "I couldn't see him."
    "I tried to shake my head." with hpunchtiny
    "Why is it so warm?"
    "My head hurts..."
    camera:
        linear 0.2 blur 30
        linear 0.5 blur 0
    "I groaned."
    play music suspensestrade fadeout 0.5 fadein 0.5
    s weld "Does it hurt?"
    show basement filming:
        easein 0.2 xalign 0.3
    pause 0.2
    "I jerked upright and tried to see behind me, where his voice came from."
    show basement filming:
        easein 0.2 xalign 0.7
    pause 0.2
    s "You're looking more awake, at least."
    "His voice sounded strange, like it was inside a bucket."
    "I heard his footsteps get closer to me."
    show basement filming:
        easein 0.4 xalign 0.5
    pause 0.4
    s "How's your head?"
    p "Ugnn... Hurts..."
    s "I bet it does."
    s weld eyes "Do you remember why?"
    "I tried to peer through the clearing fog in my mind."
    show basement filming:
        easein 2.0 yalign 0.6
    "I remembered all the things he'd been doing to me down here."
    "The panic... the fear..."
    "Getting worse and worse until-"
    show basement filming:
        easein 0.2 yalign 0.5
    p "Oh."
    p "I... hit my head."
    s weld "That's right."
    s "You were hitting your own head."
    s "I was telling our audience about it, but some of them didn't believe me!"
    p "... Huh?"
    p "Audience?"
    show strade point with quickdissolve
    s "You're being watched."
    hide strade with quickdissolve
    s weld "They're very excited to see you die."
    "All the fear and panic, the broken glass in my brain, came back in a flood."
    play sound "audio/sfx_impact_soft2.ogg"
    "His hands gripped my shoulders." with vpunchtiny
    p "No! Wait! I don't really want to die! I was just-"
    show basement filming:
        easein 2.0 yalign 0.45
    "He grunted and pulled me upwards against the pole, pulling me to my shaking feet."
    s "That's better."
    p "I DON'T WANT TO DIE!"
    s weld eyes "Well, it's too late for that now."
    s weld "The people have been waiting, and my kiln is pre-heated."
    show basement filming:
        xalign 0.5
        easein 0.2 xalign 0.3
    pause 0.5
    show basement filming:
        easein 0.4 xalign 0.7
    pause 0.7
    show basement filming:
        easein 0.2 xalign 0.5
    "I twisted again, trying to see."
    "Sweat began to gather on my forehead."
    "He said kiln... is that why it's hot in here!?"
    s "You seem pretty awake now."
    s "So let's get started!"
    play sound "audio/sfx_iron_creak.ogg"
    "I heard a metallic creak, and a scrape."
    show strade sanity presenting at enterright
    play music torture2 fadeout 0.2 fadein 0.2
    "Then he finally emerged in my view."
    "Tears sprang to my eyes and terror exploded in my chest."
    "The metal rod in his hands was {i}glowing{/i}."
    p "No... NO NO NONO!"
    show strade sanity presenting2 with quickdissolve
    "He held it near my skin, demonstrating the heat pulsing off of it."
    $ stat_health -= 5
    show strade sanity jabbing with quickdissolve
    play sound "audio/sfx_sizzle_large.ogg"
    "Then, finally, he pressed it to my chest." with vpunchtiny
    "I screamed until I was hoarse."
    show strade sanity presenting:
        yalign 0.0
        xalign 1.0
        zoom 1.2
    with quickdissolve
    "When the rod left my skin, I watched ashes fall away."
    show basement filming:
        easein_bounce 0.2 yalign 0.53
    show strade sanity presenting:
        easein_bounce 0.2 yalign 1.0
    "I shook and my knees collapsed under me."
    show strade sanity presenting3:
        yalign 1.0
        xalign 1.0
        zoom 1.2
    with quickdissolve
    s "Stand up!"
    show strade sanity jabbing:
        yalign 1.0
        xalign 1.0
        zoom 1.2
    with quickdissolve
    "The rod was thrust towards my knees."
    show basement filming:
        easein_bounce 0.1 yalign 0.5
    show strade sanity jabbing:
        easein_bounce 0.1 yalign 0.0
    "I sprang back to my feet, trying to escape it."
    p "Ple-e-ease..."
    "I was sobbing now."
    $ stat_health -= 5
    play sound "audio/sfx_sizzle_medium.ogg"
    "He pressed the hot tip against the inside of my thigh and I screamed again." with vpunchtiny
    show basement filming:
        easein_bounce 0.2 yalign 0.53
    show strade sanity jabbing:
        easein_bounce 0.2 yalign 1.0
    play sound "audio/sfx_sizzle.ogg"
    "As I started to collapse from pain again, he repeated the action." with vpunchtiny
    "I lost track of how many times he burned me, stopping only to check on the laptop once in a while."
    "Eventually, my screams started to weaken."
    hide strade with quickdissolve
    show basement filming:
        easeout_expo 1.0 yalign 0.7
    "I slid slowly down the pole, willing my legs to hold me."
    "But they wouldn't."
    s weld eyes "I think it's time to use the long one~"
    "He left me briefly to retrieve another red hot iron from the kiln."
    show strade sanity choke with quickdissolve
    play sound "audio/sfx_clothing_short.ogg"
    "He walked behind me and wrapped his arm around my neck." with vpunchtiny
    "I expected him to squeeze the life out of me, but he didn't."
    show basement filming:
        easeout_expo 1.0 yalign 0.5
    "He just pulled me firmly back up the pole."
    camera:
        linear 0.5 blur 30
        linear 2.0 blur 0
    "I blinked tears from my eyes and focused on the pain."
    "The smell of my burnt skin and fat."
    "My raw and bloody throat that couldn't scream anymore."
    "Then, I repeated the words that started this."
    p "Just fucking kill me already."
    play sound "audio/sfx_squeeze.ogg"
    "He squeezed me slightly in the chokehold." with vpunchtiny
    s "Your wish is my command."
    if sex:
        "He positioned the rod between my legs."
    else:
        "He positioned the rod to point at my belly from the floor."
    $ stat_health -= 20
    $ stat_sanity -= 10
    play sound "audio/sfx_sizzle_large.ogg"
    "Then he pulled it upwards." with vpunchtiny
    $ stat_health -= 20
    "My body seized in blinding pain as the molten point drove through my flesh."
    "A raspy, broken excuse of a scream escaped my ruined body."
    $ stat_health -= 20
    "He pulled, harder and harder, forcing the burning instrument through my body."
    scene red with dissolve
    $ stat_health -= 40
    stop music fadeout 2.0
    stop ambient fadeout 2.0
    "The point made it past my ribs before I finally blacked out."
    "I never saw him hold my dangling, skewered body up for the camera."
    "Broadcasting my death to hundreds of glowing screens."
    if meme:
        pause 1.0
        s weld "How's the sound?"
        s "No echo now?"
        s "Okay, great!"
        s "Before you all go, I just got plushies and they're up for sale in my-"
        s "Damn, really?"
        s "Tough crowd."
    $ deathmessage = "You lost your mind"
    $ persistent.endings.add("You lost your mind")
    $ persistent.deathcounter += 1
    $ persistent.deathtokens += 1
    $ renpy.save_persistent()
    jump death
label quietdeath:
    camera:
        linear 0.5 blur 0
    hide strade with quickdissolve
    show basement:
        easein 0.2 yalign 0.4 xalign 0.5
    pause 0.2
    show strade close serious with quickdissolve
    play music suspense fadeout 1.0 fadein 1.0
    "He leaned close and stared at me."
    "There was something different about his demeanor."
    s close syringe3 "[player_name]?"
    "The natural warmth I had gotten used to seemed to be seeping out of his words."
    "I didn't answer him."
    s close annoyedsmile "You know..."
    s "I really thought you'd be more fun than this."
    s "When I met you in the bar, I was so sure it was fate."
    s close manic "You were so exciting on the outside!"
    "Again, he looked at me expectantly."
    "I wasn't about to start giving him what he wants now."
    show strade close syringe3
    "I looked him in the eyes and made it clear I wasn't going to respond."
    $ stat_health -= 1
    $ stat_sanity -= 1
    show strade close angry
    show black:
        linear 0.1 alpha 0.0
    play sound "audio/sfx_impact_slap.ogg"
    queue sound "audio/sfx_ears_ring.ogg"
    "He slapped me across the face, hard." with hpunchhard
    hide black
    show strade close angry2
    if meme:
        p "E-"
        show strade close bored
        p "eeeeeeeeeeEEEEEEEEEEEEEEEEE!"
        s "W... What was that?"
        p "You SLAPPED me!?"
        s close question "Yeah?"
        p "What the fuck, man."
        s "You weren't responding to me."
        p "Well, I'm responding now!"
        s close thinking "Ooooh..."
        p "What?"
        p "I'm making noises now, so let's get back to what we were doing."
        s "Ah, yeahhh..."
        s "No, I still need to gut you."
        p "What!? But I'm talking!"
        s "Yeah, no, I know, but, uhhh..."
        s "Well, the thing is..."
        p "What!?"
        s "The developer used a jump instead of a call."
        p "What?"
        s close nervous "Yeah. So the next statement wasn't pushed onto a stack."
        p "What the hell are you talking about?"
        s close sadistic "Sorry, buddy."
        s "Here we go!"
        show black with eyedissolve_close
    else:
        "I reeled from the force and surprise, my ears ringing."
        "After catching my breath, I sat up straight." with vpunchtiny
        "Silently."
        show strade grabbing armsdown angry with quickdissolve
        show strade grabbing armsdown angry:
            truecenter
            easein 0.2 zoom 1.1
        play sound "audio/sfx_clothing_short.ogg"
        play music torture1 fadeout 0.2 fadein 0.2
        "He leaned in close to me and reached behind me."
        s "I'll make you scream."
        play sound "audio/sfx_cut.ogg"
        "The blade of a knife I never noticed slashed through the tape behind me."
        show strade close angry2 with quickdissolve
        "He backed away from me."
        play sound "audio/sfx_shuffle.ogg"
        "I shifted my weight, trying to get up." with vpunchtiny
        $ stat_health -= 1
        $ stat_sanity -= 1
        show strade close angry3
        play sound "audio/sfx_knife_swing.ogg"
        "At the same time, he lifted my heel and slashed just behind it, severing the tendon." with hpunchtiny
        show black with eyedissolve_close
        "I couldn't help but crumple and bite down on a groan of pain."
    $ stat_health -= 5
    $ stat_sanity -= 5
    hide strade
    hide black
    show strade quietdeath1
    play music torture2 fadeout 0.2 fadein 0.2
    play sound "audio/sfx_knife_stab.ogg"
    "The knife plunged into my upper thigh." with vpunch
    if meme:
        p "Aaaaah!"
    else:
        "Cries of pain built up behind my teeth."
    show strade quietdeath2
    play sound "audio/sfx_clothing_short.ogg"
    "He pulled my body under him with the knife lodged in my leg." with vpunchtiny
    if meme:
        s "No hard feelings!"
    else:
        s "I wanted to get to {i}know{/i} you."
    $ stat_health -= 1
    show strade quietdeath3
    play sound "audio/sfx_knife_swing.ogg"
    "He yanked the bloody knife from my thigh." with vpunchtiny
    $ stat_health -= 1
    show strade quietdeath4
    play sound "audio/sfx_impact_soft2.ogg"
    "I tried to push him away, but every attempt was viciously stopped with the knife." with vpunchtiny
    "Still, I fought him with my bloodied arms desperately."
    if meme:
        s quietdeath5 "Probably should have spoken up sooner!"
    else:
        s quietdeath5 "But I guess I'll have to find out what's inside by-"
    $ stat_health -= 40
    show strade quietdeath6
    play sound "audio/sfx_impact_bone.ogg"
    "I screamed to the ceiling as he slammed the knife into my sternum and tore me open." with vpunchhard
    if not meme:
        s "-Myself."
        "Every expression of pain I'd refused came tearing out of my mouth now."
    $ stat_health -= 10
    show strade quietdeath7
    play sound "audio/sfx_gore_bite.ogg"
    "He shoved his hand into my open gut roughly." with vpunchtiny
    "My scream turned into a lurch from the feeling of foreign pressure suddenly inside me."
    $ stat_health -= 10
    show strade quietdeath8
    play sound "audio/sfx_gore_wet.ogg"
    "Sickening horrific pulling, as he gripped the bloody stuff inside me and yanked it upwards." with vpunchtiny
    if not meme:
        s "Looks like it's the same as everyone else!"
        "He laughed bitterly as my cries died in shock."
    $ stat_health -= 10
    show strade quietdeath9:
        truecenter
        easein 0.1 zoom 1.1
    if meme:
        s "{size=30}IF ONLY IT WASN'T A JUMP!{/size}" with vpunchtiny
    else:
        s "{size=30}SCREAM!{/size}" with vpunchtiny
    scene red with dissolve
    play sound "audio/sfx_drip.ogg"
    "My eyes rolled back as I choked on my own organs and my blood poured out on the floor."
    "My body convulsed until I finally went still."
    stop music fadeout 0.5
    stop ambient fadeout 0.5
    "And silent."
    $ deathmessage = "You refused to entertain him"
    $ persistent.endings.add("You refused to entertain him")
    $ persistent.deathcounter += 1
    $ persistent.deathtokens += 1
    $ renpy.save_persistent()
    jump death
label lovedeath:
    camera:
        linear 0.5 blur 0
    s "Ah..."
    stop music fadeout 1.0
    "He chewed his lip for a moment, as if he was wrestling with some concept in his head."
    label lovedeathalt:
    stop music fadeout 1.0
    if lover > 4:
        jump mutuallovedeath
    hide strade with quickdissolve
    show basement:
        easein 0.2 yalign 0.4
    pause 0.2
    "I flinched as he suddenly moved again."
    show strade close2 blush:
        yalign 0.0
        zoom 1.0
    with quickdissolve
    play music torture3 fadein 0.5
    play sound "audio/sfx_impact_soft2.ogg"
    "He dropped to his knees, straddling my legs."
    s close2 blush2 "I just..."
    "I froze."
    "What is happening!?"
    show strade headhold blushtouch with quickdissolve
    "First he extended a hand to caress the side of my face."
    show strade lovedeath1 with quickdissolve
    if not meme:
        $ chainremover = True
    play sound "audio/sfx_clothing_short.ogg"
    "Then he leaned in so close that I could feel his breath on the other side of my neck."
    "I shivered as he pressed his nose and mouth to my skin and sucked in a deep breath."
    s lovedeath2 "Can't get enough of you."
    show strade lovedeath1
    "His mumbling voice was so close to my neck, my hairs stood up."
    show strade lovedeath3 with quickdissolve
    if sex:
        "A surprised half-yelp escaped me at the unexpected feeling of his tongue."
        "He licked along my collar bone slowly."
        "I was too shocked to react."
    "The sense of internal alarm I had cultivated throughout my time with him was blaring."
    "This is too close, he's too-"
    $ stat_health -= 1
    show strade lovedeath4
    play sound "audio/sfx_impact_soft2.ogg"
    "I gasped as his teeth clamped down on the base of my neck." with vpunchtiny
    "At first it seemed playful, but he kept biting harder."
    "I squirmed and tried to push him away."
    $ stat_health -= 1
    show strade lovedeath5
    play sound "<from 0 to 0.1>audio/sfx_gore_bite.ogg"
    "He responded by shoving his body against me, and breaking skin." with vpunchtiny
    "I cried out wordlessly, knowing by now that begging wouldn't get me anywhere."
    "A sound came out of him that was more like a growl than anything human."
    "My struggling became more desperate."
    "I was sure he was going to tear my throat out."
    show strade lovedeath6 with quickdissolve
    "But he finally relented and let go, as a few drops of blood trickled down my chest."
    s "I want to hear more..."
    if meme:
        p "Wait, Strade, hold on."
        s "Hmm?"
        p "Look, I'm trying to take you seriously, but from my perspective it REALLY looks like you're snorting the chains."
        show strade lovedeath7 with quickdissolve
        s "What?"
        p "... Never mind."
    else:
        "I'd seen him like this before, and I knew where it was leading."
        p "Slow down! Please, you're-"
        show strade lovedeath7 with quickdissolve
        play sound "audio/sfx_clothing_short.ogg"
        $ chainremover = False
        "I was cut off by the surprise of him suddenly moving again."
    "He backed off just enough to push my legs out of the way." with vpunchtiny
    "I winced in discomfort."
    if bound:
        "The position was awkward and put a lot of strain on my wrists still bound to the pole."
    show strade lovedeath8
    "Once again, my attention was caught by the gleam of the knife."
    if sex:
        play sound "audio/sfx_cut.ogg"
        "He slashed through my underwear." with vpunchtiny
    else:
        $ stat_health -= 2
        "He raked the knife over my collarbone, starting a new set of red lines, running down my body." with vpunchtiny
    "Something calmer in my mind told me to stop struggling and let him do what he wants."
    "But it was just a whisper."
    play sound "audio/sfx_impact_soft2.ogg"
    "The animal inside me was in control, and it forced me to thrash against him." with vpunchtiny
    "My energy echoed through him."
    if sex:
        show strade lovedeath9
        "He undid his pants and ground against me fervently." with vpunchtiny
        "My heart slammed against my chest as he spat into his hand and slicked it over himself."
        "Absolutely no patience."
        show strade lovedeath10
        play sound "audio/sfx_impact_soft2.ogg"
        "He positioned himself and slammed inside me, burying himself to the hilt and eliciting a sharp scream." with vpunchtiny
        show strade lovedeath11
        "As I cried out, he started thrusting roughly." with vpunchtiny
        "He was so careless, I was sure he must have been hurting himself too."
        "Yet he just moved faster, harder."
        "The sweat and fear and noise kept growing."
        $ stat_health -= 1
        show strade lovedeath5
        play sound "<from 0 to 0.2>audio/sfx_gore_bite.ogg"
        "His teeth sank into my bleeding neck again." with vpunchtiny
        "I tried to stifle a scream, knowing it would only excite him."
        "He panted through his teeth as he found a rhythm." with vpunchtiny
        "The friction between us started to lessen."
        "I didn't want to think about why."
        "But I couldn't help but notice the feeling of his shaft stretching me."
        "Again and again."
    else:
        show strade lovedeath5 with vpunch
        "His mouth returned to my mangled neck."
        $ stat_health -= 1
        play sound "audio/sfx_gore_bite.ogg"
        "His teeth tore through my skin like a ravenous predator." with vpunchtiny
        "I squirmed and cried as he gripped my shoulder in his mouth."
        "His careless movements and lack of patience terrified me more than the damage he was causing."
        "The noise between us was reaching a fever pitch."
        "Our limbs and sweat in a tangle stained with blood."
    show strade lovedeath12 with quickdissolve
    s "Ha..."
    s lovedeath9 "Scream."
    "I was so distracted by the crescendo of sensation and energy that I didn't process his command."
    show strade lovedeath13
    "And I didn't notice him grab the knife again."
    s "I want you to..."
    $ stat_health -= 30
    $ stat_sanity -= 5
    show effect_bloodsplatter_thick
    play sound "audio/sfx_knife_stab.ogg"
    s lovedeath14 "SCREAM!" with vpunchtiny
    play sound "audio/sfx_gore_wet.ogg"
    "I obeyed mindlessly as the blade sank into the side of my ribs."
    show strade lovedeath10
    if sex:
        if meme:
            play sound "audio/sfx_bonk.ogg"
        else:
            play sound "audio/sfx_impact_pole.ogg"
        "He started fucking me so hard that my head slammed against the metal pole behind me." with vpunchtiny
    "His aggression matched my pain and terror exactly."
    $ stat_health -= 5
    show strade lovedeath8 blood
    play sound "audio/sfx_knife_swing.ogg"
    "He tore the knife out of me."
    $ stat_health -= 10
    $ stat_sanity -= 5
    show strade lovedeath15
    show effect_bloodsplatter
    play sound "<from 0 to 0.5>audio/sfx_knife_stab_repeated.ogg"
    "And stabbed me again." with vpunch
    if sex:
        "Screaming and slamming and moaning started to blur together."
        "The bloody tempest between us seemed to erase our minds."
        "Until he finally came, screaming along with me."
        "And both of our voices died together."
    else:
        "Screaming and stabbing and bleeding all seemed to blur together."
        "The bloody tempest between us seemed to erase our minds."
        "He was screaming too."
        "Until I couldn't anymore."
    stop music fadeout 1.0
    stop ambient fadeout 1.0
    scene red with dissolve
    $ stat_health -= 100
    $ stat_sanity -= 100
    if sex:
        "Until my blood spilled out and my body turned cold."
    else:
        "Blood spilling out of me onto the floor."
        "Until my body turned cold."
    pause 1.0
    $ deathmessage = "He loved you too much"
    $ persistent.endings.add("He loved you too much")
    $ persistent.deathcounter += 1
    $ persistent.deathtokens += 1
    $ renpy.save_persistent()
    jump death
label mutuallovedeath:
    camera:
        linear 0.5 blur 0
    "With all the tortures I'd endured, somehow his hesitation struck me and twisted my insides."
    "I just wanted him to move, for him to lay his hands on me again."
    "I leaned towards him, caught in some magnetic pull."
    "I imagined him, touching me."
    "Holding me."
    hide strade with quickdissolve
    show basement:
        easein 0.2 yalign 0.4
    pause 0.2
    show strade headhold adoring with quickdissolve
    play music reversal3 fadein 0.5
    "He reached out a hand to my face, and I immediately melted into it."
    show strade headhold adoring2 with quickdissolve
    "Then, he pulled it away."
    "My breath seemed to follow, pulled out of my mouth and away, leaving me empty."
    show strade headhold adoring3
    "His teeth flashed."
    "He saw right through me."
    "Through my skin, blood, bones... to the desperation holding me together."
    s headhold adoring4 "You want more?"
    if meme:
        "{nw}"
        show strade headhold with quickdissolve
        p "Strade, I bought or pirated this game."
        p "I saw the warnings."
        p "I got every ending including this one,"
        p "And I unlocked memelord mode with 50 death tokens."
        p "I clearly want more."
        s headhold blushtouch "Woah!"
        s "That's... very flattering, actually."
        s headhold adoring5 "You should show me more~" with quickdissolve
    else:
        "I trembled, not fully wanting to admit what I felt."
        "But I couldn't lie."
        "I nodded at him."
        s headhold adoring5 "Show me~"
    "I could feel my cheeks getting hotter."
    "What did he expect me to say? To do?"
    if sex:
        play sound "audio/sfx_impact_soft2.ogg"
        "Before I could think better of it, I let my knees fall to the side."
        show strade headhold adoring6
        "I spread my legs and exposed the last shred of vulnerability I still had agency over." with hpunchtiny
    else:
        "Some part of me understood."
        show strade headhold adoring6
        play sound "audio/sfx_impact_soft2.ogg"
        "I dropped my head and exposed the injured side of my leg to him." with hpunchtiny
    "My display had an obvious effect on him."
    hide strade with quickdissolve
    show basement:
        easein 0.2 yalign 0.3
    pause 0.2
    show strade grind1 with quickdissolve
    "He stood back and looked down at me."
    play sound "audio/sfx_shuffle.ogg"
    "Then he dragged a boot slowly across the floor."
    if sex:
        "As if he was daring me to shut them, to stop him."
    else:
        "As if he was daring me to guard myself, to stop him."
    "But I didn't."
    $ stat_sanity -= 1
    show strade grind2
    play sound "audio/sfx_impact_soft.ogg"
    if sex:
        "The jagged tread of his sole finally pressed between my thighs." with vpunchtiny
    else:
        "The jagged tread of his sole finally pressed into my stitches." with vpunchtiny
    s grind3 "You're blushing!"
    "His voice had that manic edge that I'd heard before."
    "Something deep inside me was trying to warn me about that sound."
    show strade grind2
    play sound "audio/sfx_shuffle.ogg"
    "He put pressure behind his foot and those thoughts were squeezed from my mind." with vpunchtiny
    if sex:
        "I whined under the pressure, wondering through euphoria if he could feel my heat through his boot."
        "As it had so many times before, pleasure bled into pain."
    "He ground his foot into me as I began to squirm."
    show strade grind4 with quickdissolve
    s "You want it, don't you?"
    s "You {i}want{/i} me to hurt you."
    $ stat_sanity -= 1
    show strade grind5
    "The heel of his boot was crushing me with bruising force." with vpunchtiny
    "I opened my mouth to answer him, but all that came out was a strained moan."
    show strade grind4 with quickdissolve
    s "Did I break you?"
    if meme:
        p "Nah, I came like this."
        s grind5 "Not yet you haven't."
    show black with eyedissolve_close
    show strade grind2
    "With the pain welling up and mixing with my desire, something started to click for me."
    "I remembered every time he hurt me."
    "Always bringing me and himself right to the edge."
    "Pain, pleasure, reason."
    "He kept pushing me closer and closer to a fire."
    hide black with eyedissolve_open
    "I opened my eyes and finally saw the dancing flames in his head."
    p "Please..."
    show strade grind1
    "My voice froze him."
    "I wasn't begging for mercy this time."
    if sex:
        p "Hurt me, fuck me, tear me apart..."
    else:
        p "Hurt me... Tear me apart..."
    "The requests fell out of me with no pride left to hold them back."
    "He stared down at me as he processed my plea."
    show black
    pause 0.25
    hide black
    show strade finalchoke1 with vpunch
    if bound:
        play sound "audio/sfx_clothing_short.ogg"
        "In the next moment he was over me, surrounding me, as he slashed at the tape holding my wrists together."
    else:
        play sound "audio/sfx_clothing_short.ogg"
        "In the next moment he was over me, surrounding me."
    "He dragged my limp and willing body across the floor until I was flat on my back."
    show strade finalchoke2
    if sex:
        show effect_bloodsplatter
        $ stat_health -= 1
        play sound "audio/sfx_cut.ogg"
        "He grabbed my underwear and sloppily cut through it, leaving a deep gash just under my pelvis." with vpunchtiny
        $ stat_health -= 1
        "My body jerked in response to the burning sting, but he barely noticed."
        "He was too busy frantically undoing his own pants and positioning himself."
    show strade finalchoke3
    "I knew he would be rough. I knew it would hurt."
    "I didn't care."
    if sex:
        "I let him move my legs and relaxed my body as he shoved himself into me."
        play sound "audio/sfx_impact_soft_hit.ogg"
        "I yelped as his hips slammed into mine, well before I could adjust to him." with vpunchtiny
    else:
        $ stat_health -= 1
        show effect_bloodsplatter
        "He brandished his knife and sloppily cut a line at my waist."
        "Then his frantic roving hands teased at my new and old injuries."
        "Squeezing and pinching skin that had only just begun to heal."
    show strade finalchoke4
    "Despite everything my body was reporting,"
    "I was more focused on him."
    "There was something about the way he looked at me."
    if sex:
        "His body rocked against me in the motion of sex, but he seemed focused on something else."
    else:
        "He gripped at my bloody skin with bruising force, but he seemed focused on something else."
    "Something like triumph."
    "My body was waking up to his."
    if sex:
        "I wondered if his triumph was the conquest of this rough fucking on his cold basement floor."
        "I started to move my own hips with him." with vpunchtiny
        "Arousal was clouding his expression, but his eyes were still clear."
    else:
        "I wondered if his triumph was the pain he sent through my nerves."
        "The way it made me squirm under him and cry."
    show strade finalchoke5 with quickdissolve
    "His hands crept up my body, carrying his weight with them."
    "No... his triumph was something else."
    "His fingers slid over my chest."
    "He was looking at me like he had destroyed something magnificent."
    show strade finalchoke6 with quickdissolve
    "His palms settled on my neck."
    "Destruction is too simple."
    "His fingers tightened around me."
    "He was looking at me like he'd {i}built{/i} something magnificent."
    show strade finalchoke7
    if meme:
        play sound "audio/sfx_meme_squeeze.ogg"
    else:
        play sound "audio/sfx_squeeze.ogg"
    if sex:
        "My panting abruptly stopped as my throat closed between his hands."
        "He kept slamming into me, stretching and filling me."
    else:
        "My whimpers and moans abruptly stopped as my throat closed between his hands."
    "My eyes rolled back as his full weight slowly crushed my windpipe."
    if sex:
        "He was all around me, inside me."
    else:
        "He was all around me, smothering me."
    "Bringing me closer and closer to his edge."
    show strade finalchoke8 as finachokeover:
        alpha 0
        linear 5.0 alpha 1.0
    "The fire in my lungs seemed to spread through my limbs."
    "To every stitched cut, bruise, and missing chunk of flesh."
    "It was ecstasy."
    scene white with Dissolve(1.5)
    stop music fadeout 1.0
    stop ambient fadeout 1.0
    "Once you stare into the sun long enough, you can't see anything else."
    "I shared in his addiction now; his ravenous hunger for light and life."
    "I opened my eyes and body."
    $ stat_health -= 100
    $ stat_sanity -= 100
    pause 1.5
    $ greenbars = True
    $ stat_health += 100
    $ stat_sanity += 100
    pause 1.0
    if achievement.has("ach_uno_reverse") != True:
        $ persistent.ach_uno_reverse = True
        $ achievement.grant("ach_uno_reverse")
        $ renpy.notify("{image=diamond} Achievement Unlocked: REVERSE")
        init:
            $ achievement.register("ach_uno_reverse")
            $ achievement.sync()
            $ renpy.save_persistent()
            if persistent.ach_uno_reverse == True and achievement.has("ach_uno_reverse") != True:
                $ achievement.grant("ach_uno_reverse")
                $ achievement.register("ach_uno_reverse")
                $ achievement.sync()
    "And I let him inside."
    pause 0.5
    $ deathmessage = "You loved him too much"
    $ persistent.endings.add("You loved him too much")
    $ persistent.deathcounter += 1
    $ persistent.deathtokens += 1
    $ renpy.save_persistent()
    jump death
label death:
    $ renpy.choice_for_skipping()
    $ _skipping = False
    play audio "audio/sfx_cymbal_slide.ogg"
    play audio ["<silence 1.8>","audio/sfx_chain_winch.ogg"]
    if len(persistent.endings) >= 21 and achievement.has("ach_collector") != True:
        $ persistent.ach_collector = True
        $ achievement.grant("ach_collector")
        $ renpy.notify("{image=diamond} Achievement Unlocked: COLLECTOR")
        init:
            $ achievement.register("ach_collector")
            $ achievement.sync()
            $ renpy.save_persistent()
            if persistent.ach_collector == True and achievement.has("ach_collector") != True:
                $ achievement.grant("ach_collector")
                $ achievement.register("ach_collector")
                $ achievement.sync()
    if achievement.has("ach_dead_club") != True:
        $ persistent.ach_dead_club = True
        $ achievement.grant("ach_dead_club")
        $ renpy.notify("{image=diamond} Achievement Unlocked: DEAD CLUB")
        init:
            $ achievement.register("ach_dead_club")
            $ achievement.sync()
            $ renpy.save_persistent()
            if persistent.ach_dead_club == True and achievement.has("ach_dead_club") != True:
                $ achievement.grant("ach_dead_club")
                $ achievement.register("ach_dead_club")
                $ achievement.sync()
    if persistent.deathcounter >= 100 and achievement.has("ach_professional") != True:
        $ persistent.ach_professional = True
        $ achievement.grant("ach_professional")
        $ renpy.notify("{image=diamond} Achievement Unlocked: PROFESSIONAL")
        init:
            $ achievement.register("ach_professional")
            $ achievement.sync()
            $ renpy.save_persistent()
            if persistent.ach_professional == True and achievement.has("ach_professional") != True:
                $ achievement.grant("ach_professional")
                $ achievement.register("ach_professional")
                $ achievement.sync()
    if persistent.deathtokens == 69 and achievement.has("ach_nice") != True:
        $ persistent.ach_nice = True
        $ achievement.grant("ach_nice")
        $ renpy.notify("{image=diamond} Achievement Unlocked: NICE")
        init:
            $ achievement.register("ach_nice")
            $ achievement.sync()
            $ renpy.save_persistent()
            if persistent.ach_nice == True and achievement.has("ach_nice") != True:
                $ achievement.grant("ach_nice")
                $ achievement.register("ach_nice")
                $ achievement.sync()
    hide screen bar_HP
    hide screen bar_sanity
    if meme:
        $ randomchance_unalive = random.randint(1, 20)
        if randomchance_unalive == 20:
            play music shittyloop fadein 0.5
            show deathdrip onlayer screens zorder 100
            show deathdrip2 onlayer screens zorder 100
            $ renpy.pause(1.0, hard=True)
            show unalivescreen_bg onlayer screens zorder 101
            show unalived_sun onlayer screens zorder 101:
                xoffset 430
                yoffset -190
            show unalived_cloud1 onlayer screens zorder 102:
                xoffset -400
                yoffset -230
            show unalived_cloud2 onlayer screens zorder 103:
                xoffset -440
                yoffset -150
            show unalived_strade onlayer screens zorder 104:
                xoffset -450
                yoffset 20
            show unalived_ren onlayer screens zorder 104:
                xoffset 450
                yoffset 20
            play sound ["<silence 0.5>","audio/sfx_coin.ogg"] volume 0.5
            show deathtoken_get onlayer screens zorder 105:
                xpos 640
                ypos 380
            $ renpy.pause(1.5, hard=True)
            show screen unalive(deathmessage)
            $ renpy.pause(hard=True)
        else:
            pass
    play music death
    show deathdrip onlayer screens zorder 100
    show deathdrip2 onlayer screens zorder 100
    $ renpy.pause(1.0, hard=True)
    show deathscreen_bg onlayer screens zorder 101
    show deathscreen_splatter onlayer screens zorder 102
    show deathscreen_bg2 onlayer screens zorder 103
    show deathscreen_chains onlayer screens zorder 104
    play sound ["<silence 0.5>","audio/sfx_coin.ogg"] volume 0.5
    show deathtoken_get onlayer screens zorder 105:
        xpos 640
        ypos 380
    $ renpy.pause(1.5, hard=True)
    show screen death(deathmessage)
    $ renpy.pause(hard=True)
label survive:
    $ renpy.choice_for_skipping()
    $ _skipping = False
    hide screen bar_HP
    hide screen bar_sanity
    $ renpy.pause(1.0, hard=True)
    show survivalchains onlayer screens zorder 100
    show survivescreen_bg onlayer screens zorder 101
    if deathmessage == "You belong to him now":
        play audio ["<silence 1.0>","audio/sfx_chain_winch.ogg"]
        show survival_movingchains onlayer screens zorder 102
    else:
        play audio ["<silence 3.6>","audio/sfx_chain_snap.ogg"]
        show survival_brokenchains onlayer screens zorder 102
    show survivescreen_bg2 onlayer screens zorder 103
    show surviveline1 onlayer screens zorder 104
    show surviveline2 onlayer screens zorder 105
    $ renpy.pause(3.5, hard=True)
    show screen survive(deathmessage)
    $ renpy.pause(hard=True)
label autoscreenshot:
    if len(persistent.screenshots) >= 10 and achievement.has("ach_photographer") != True:
        $ persistent.ach_photographer = True
        $ achievement.grant("ach_photographer")
        $ renpy.notify("{image=diamond} Achievement Unlocked: PHOTOGRAPHER")
        init:
            $ achievement.register("ach_photographer")
            $ achievement.sync()
            $ renpy.save_persistent()
            if persistent.ach_photographer == True and achievement.has("ach_photographer") != True:
                $ achievement.grant("ach_photographer")
                $ achievement.register("ach_photographer")
                $ achievement.sync()
    $ renpy.show_layer_at(Transform(xoffset= 1500), 'screens')
    "{nw}"
    $ renpy.run(Screenshot())
    $ renpy.show_layer_at(Transform(xoffset= 0), 'screens')
    return
label screenshot_ach_checker:
    if len(persistent.screenshots) >= 10 and achievement.has("ach_photographer") != True:
        $ persistent.ach_photographer = True
        $ achievement.grant("ach_photographer")
        $ renpy.notify("{image=diamond} Achievement Unlocked: PHOTOGRAPHER")
        init:
            $ achievement.register("ach_photographer")
            $ achievement.sync()
            $ renpy.save_persistent()
            if persistent.ach_photographer == True and achievement.has("ach_photographer") != True:
                $ achievement.grant("ach_photographer")
                $ achievement.register("ach_photographer")
                $ achievement.sync()
    return
label screenshotmeme:
    $ renpy.show_layer_at(Transform(xoffset= 0), 'screens')
    show gameframe
    s close annoyedsmile "Okay, very funny."
    p "I film YOU! :D"
    s close slutty "Yeah, yeah. Answer the question already!"
    hide gameframe
    return
label surprise_looper:
    if keep_surprise_1 == "joker":
        s knee gentle "I thought you were pretty serious at first."
        s knee laugh "But then you made me laugh."
    if keep_surprise_1 == "talker" or keep_surprise_2 == "talker":
        s knee thinking "You were so quiet at first..."
        s knee wistful "It made it feel even more special when you finally opened up for me."
    if keep_surprise_1 == "fighterpositive" or keep_surprise_2 == "fighterpositive":
        s knee thinking "You were so afraid and gentle."
        if fighter_surprise_ren:
            s knee serious "At least until you had a chance to blame Ren."
            s knee sadistic "He might not forgive you so easily for {i}that{/i} one!"
        else:
            s knee -thinking "Until you tried to attack me!"
    if keep_surprise_1 == "fighternegative" or keep_surprise_2 == "fighternegative":
        s knee thinking "You were one of the strong ones."
        s knee -thinking "I do like that, you know."
        s knee wistful "But then... you showed me a gentle side too."
    if keep_surprise_1 == "loverpositive" or keep_surprise_2 == "loverpositive":
        s knee thinking "You definitely didn't like me at first."
        s knee sadistic "I won't blame you for that, of course."
        s "I know I can be quite... rough."
        s knee thinking "But then you had a bit of a change of heart, eh?"
    if keep_surprise_1 == "lovernegative" or keep_surprise_2 == "lovernegative":
        s knee thinking "You seemed to like me quite a bit."
        s knee gentle "I thought you might be a bit strange, liking this man who makes you bleed."
        s knee wistful "It was when you got angry, though, that I became very interested."
    if keep_surprise_1 == "crierpositive" or keep_surprise_2 == "crierpositive":
        s knee thinking "Well, you seemed quite tough."
        s "One of those hard, stoic types."
        s knee gentle "At least, until I saw you cry."
    if keep_surprise_1 == "criernegative" or keep_surprise_2 == "criernegative":
        s knee thinking "Well, you struck me as the sensitive type."
        s knee -thinking "And I admit, I do very much enjoy that type."
        s knee gentle "But then, you became so tough when you fell down the stairs."
    if keep_surprise_1 == "spare" or keep_surprise_2 == "spare":
        s knee serious "There was last night."
        s knee sadistic "You could have killed me. You could have escaped."
        s knee gentle "But you didn't."
        s "You didn't make the logical choice."
        s knee wistful "You just stood there."
    return
label dream_label:
    if dreaming == "box":
        play music dream1 fadein 0.5
        "I'm in a box."
        "A moving box."
        "Dark shapes of a world outside rushed past me."
        "Like a car... but I wasn't driving."
        "Why am I so afraid?"
        show dreamname onlayer screens zorder 200
        dream "Are you ready to live?"
        hide dreamname onlayer screens
        "The car is going too fast."
        "I can't focus!"
        p "Let me out!"
        show dreamname onlayer screens zorder 200
        dream "You're already out."
        dream "This isn't a test drive."
        hide dreamname onlayer screens
        p "You're going too fast!"
        p "There's fire!" with hpunchtiny
        show dreamname onlayer screens zorder 200
        dream "You're already burning."
        dream "Living."
        hide dreamname onlayer screens
        p "PLEASE LET ME OUT!!!"
        show dreamname onlayer screens zorder 200
        dream "Oh..."
        dream "I love you so much." with hpunch
        hide dreamname onlayer screens
    if dreaming == "city":
        play music dream1 fadein 0.5
        "I was somewhere up high."
        "The window was hard to see through."
        "Cold."
        show dreamname onlayer screens zorder 200
        dream "Are you down there?"
        hide dreamname onlayer screens
        "I tried to see, but it was blurry and dark."
        "City lights bled through the window, into my eyes."
        p "I don't know, I can't see."
        show dreamname onlayer screens zorder 200
        dream "If you're not down there, where can you be?"
        hide dreamname onlayer screens
        p "What do you mean?"
        p "I'm down there..."
        p "I just can't see!"
        "I pushed my face against the window and it stretched."
        show dreamname onlayer screens zorder 200
        dream "Are you?" with hpunch
        hide dreamname onlayer screens
        "My fingers began to poke through the glass."
        "My weight pushed it further and further out."
        "But I still couldn't see."
        show dreamname onlayer screens zorder 200
        dream "You can stay with me, here."
        hide dreamname onlayer screens
        "I pushed..."
        "My face slid through, followed by my body."
        "And I fell."
        show dreamname onlayer screens zorder 200
        dream "I love you so much." with vpunch
        hide dreamname onlayer screens
    if dreaming == "mountain":
        play music dream1 fadein 0.5
        "My body ached from climbing."
        "That's right... I was climbing a tree."
        "I grabbed and pulled, fighting through a thick canopy."
        show dreamname onlayer screens zorder 200
        dream "Can you see it yet?"
        hide dreamname onlayer screens
        "Frustration and sharp branches clawed at me."
        p "Just... a little more."
        show dreamname onlayer screens zorder 200
        dream "Are you looking?"
        hide dreamname onlayer screens
        "My head burst into clear night air."
        "I saw a mountain, and a forest."
        show dreamname onlayer screens zorder 200
        dream "Look."
        hide dreamname onlayer screens
        p "At what? What am I supposed to-"
        "My body froze."
        "Cold sweat covered my palms."
        p "Where are they?"
        "Something smiled, and I stared into the sky."
        "There was no moon. There were no stars."
        p "No..."
        "There was nothing. Only nothing."
        "I looked down as the world shifted."
        show dreamname onlayer screens zorder 200
        dream "Why don't you let go?"
        hide dreamname onlayer screens
        "My hands slipped as I tried to grasp the rough branches."
        "They flowed through my fingers as my legs dangled into the sky."
        p "NO!" with hpunch
        "I couldn't hold on. They wouldn't stay still."
        show dreamname onlayer screens zorder 200
        dream "I love you so much." with hpunch
        hide dreamname onlayer screens
        "I fell into the void."
    if dreaming == "desert":
        play music dream1 fadein 0.5
        "I struggled to breathe."
        "Something weighed down on my body."
        show dreamname onlayer screens zorder 200
        dream "Are you here yet?"
        hide dreamname onlayer screens
        "I struggled under the weight as panic travelled through my nerves."
        "I can't breathe! I- I..."
        "I thrashed in terror, and the sand fell away around me."
        show dreamname onlayer screens zorder 200
        dream "Are you coming to see me?"
        dream "Will you ask for me?"
        hide dreamname onlayer screens
        "I blinked away the last grains and tried to see where I was."
        "Nothing but darkness and warm sand."
        "I tried to see a horizon, but I couldn't focus."
        show dreamname onlayer screens zorder 200
        dream "There will be blood here."
        dream "But not yours."
        hide dreamname onlayer screens
        p "Hello?"
        p "Who are you?"
        "I tried to stand up, but I couldn't seem to get a foothold."
        "The sand kept shifting under me."
        p "PLEASE!" with vpunch
        show dreamname onlayer screens zorder 200
        dream "Exquisite vitality..."
        dream "Sublime profanity..."
        hide dreamname onlayer screens
        "I sank into the softness and screamed."
        show dreamname onlayer screens zorder 200
        dream "I love you so much." with hpunch
        hide dreamname onlayer screens
    if dreaming == "winter":
        play music dream1 fadein 0.5
        "I gasped and sat up."
        "As my eyes adjusted slowly, I took in the soft waves of snow."
        "It fell around me, in thick warm clumps."
        show dreamname onlayer screens zorder 200
        dream "Are you listening?"
        hide dreamname onlayer screens
        "Of course, none of that was real."
        "Silence and snow surrounded me."
        "Softly caressing me."
        show dreamname onlayer screens zorder 200
        dream "Why won't you listen?"
        hide dreamname onlayer screens
        "I looked for the voice."
        p "I {i}am{/i} listening."
        "No wind or muted snowfall penetrated my cloak."
        "I am happy here."
        "I am safe here."
        show dreamname onlayer screens zorder 200
        dream "You are not here."
        hide dreamname onlayer screens
        "The voice!"
        p " " with vpunch
        "I screamed at the voice."
        p " " with vpunch
        "I screamed again."
        "Why couldn't I hear!?"
        show dreamname onlayer screens zorder 200
        dream "I will listen for you."
        dream "And you will scream for me."
        hide dreamname onlayer screens
        p " " with vpunchhard
        show dreamname onlayer screens zorder 200
        dream "I love you so much." with hpunch
        hide dreamname onlayer screens
    if dreaming == "reflection":
        play music dream1 fadein 0.5
        "I blinked and strained to see in the darkness."
        "Slowly, I began to make out a shape."
        "It moved with me."
        show dreamname onlayer screens zorder 200
        dream "Who am I?"
        hide dreamname onlayer screens
        "I fearlessly reached out and touched the moving shape."
        "My fingers met soft, familiar flesh."
        p "Oh."
        p "It's me."
        show dreamname onlayer screens zorder 200
        dream "It's me."
        hide dreamname onlayer screens
        "It was my skin, I could feel it."
        "I could tell by the electricity inside it."
        p "That's me."
        "I moved and my reflection moved with me."
        show dreamname onlayer screens zorder 200
        dream "Are you sure?"
        hide dreamname onlayer screens
        "My fingertips halted, gently pressed against my own."
        "I tried to focus on the details."
        "What do I look like?"
        "What am I supposed to look like?"
        "Who is this?"
        show dreamname onlayer screens zorder 200
        dream "{i}It's me.{/i}"
        hide dreamname onlayer screens
        "Filled with sudden revulsion, I pulled back."
        "But {i}I{/i} did not."
        "I reached for my throat as I stumbled backwards."
        show dreamname onlayer screens zorder 200
        dream "I love you so much." with hpunch
        hide dreamname onlayer screens
    if dreaming == "river":
        play music dream2 fadein 0.5
        show pitchblack:
            alpha 0
            linear 5.0 alpha 1.0
        "I woke up and tried to blink my grogginess away."
        "Vertigo twisted my senses as I realized I was standing."
        "Surrounding me in all directions was an immutable and pervasive {i}grey{/i}."
        "Somehow it was oppressive and solid, not the simple absence of colour."
        "It pressed upon me, thick and unyielding."
        "Like gravity, it beckoned me down, back to sleep."
        "When I lowered my gaze, I was surprised to see water."
        "Water, in every direction, as far as I could see."
        "Yet it flowed; It wasn't still."
        "My eyelids fluttered."
        show blue_dream
        show dreamname onlayer screens zorder 200
        if achievement.has("ach_blue_dream") != True:
            $ persistent.ach_blue_dream = True
            $ achievement.grant("ach_blue_dream")
            $ renpy.notify("{image=diamond} Achievement Unlocked: BLUE DREAM")
            init:
                $ achievement.register("ach_blue_dream")
                $ achievement.sync()
                $ renpy.save_persistent()
                if persistent.ach_blue_dream == True and achievement.has("ach_blue_dream") != True:
                    $ achievement.grant("ach_blue_dream")
                    $ achievement.register("ach_blue_dream")
                    $ achievement.sync()
        dream "{color=00cccc}You aren't supposed to be here yet.{/color}"
        hide dreamname onlayer screens
        "I gasped as I was suddenly pulled beneath the surface."
    stop music fadeout 0.5
    jump dream_wake
label mercurial_checker:
    if (sum([joker_surprise,talker_surprise,fighter_surprise,lover_surprise,crier_surprise]) > 4):
        if achievement.has("ach_mercurial") != True:
            $ persistent.ach_mercurial = True
            $ achievement.grant("ach_mercurial")
            $ renpy.notify("{image=diamond} Achievement Unlocked: MERCURIAL")
            init:
                $ achievement.register("ach_mercurial")
                $ achievement.sync()
                $ renpy.save_persistent()
                if persistent.ach_mercurial == True and achievement.has("ach_mercurial") != True:
                    $ achievement.grant("ach_mercurial")
                    $ achievement.register("ach_mercurial")
                    $ achievement.sync()
    return
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc

def on_button_pressed():
    mySprite.vy = -100
    music.play(music.create_sound_effect(WaveShape.SQUARE,
            400,
            600,
            255,
            0,
            100,
            SoundExpressionEffect.NONE,
            InterpolationCurve.LINEAR),
        music.PlaybackMode.IN_BACKGROUND)
controller.any_button.on_event(ControllerButtonEvent.PRESSED, on_button_pressed)

def on_on_overlap(sprite, otherSprite):
    sprites.destroy(otherSprite, effects.disintegrate, 500)
    music.play(music.melody_playable(music.small_crash),
        music.PlaybackMode.IN_BACKGROUND)
    game.game_over(False)
sprites.on_overlap(SpriteKind.projectile, SpriteKind.player, on_on_overlap)

projectile: Sprite = None
mySprite: Sprite = None
mySprite = sprites.create(img("""
        . . . . . . . . . . . . . . . .
        . . . . . . . . . . . . . . . .
        . . . . . . . . . b 5 5 b . . .
        . . . . . . b b b b b b . . . .
        . . . . . b b 5 5 5 5 5 b . . .
        . b b b b b 5 5 5 5 5 5 5 b . .
        . b d 5 b 5 5 5 5 5 5 5 5 b . .
        . . b 5 5 b 5 d 1 f 5 d 4 f . .
        . . b d 5 5 b 1 f f 5 4 4 c . .
        b b d b 5 5 5 d f b 4 4 4 4 b .
        b d d c d 5 5 b 5 4 4 4 4 4 4 b
        c d d d c c b 5 5 5 5 5 5 5 b .
        c b d d d d d 5 5 5 5 5 5 5 b .
        . c d d d d d d 5 5 5 5 5 d b .
        . . c b d d d d d 5 5 5 b b . .
        . . . c c c c c c c c b b . . .
        """),
    SpriteKind.player)
scene.set_background_color(9)
mySprite.ay = 300

def on_update_interval():
    global projectile
    projectile = sprites.create_projectile_from_side(img("""
            ...ffffff..........ccc..
            ...ff22ccff.......c44f..
            ....fffccccfff...c442f..
            ....cc24442222ccc4422f..
            ...c99b222222222cc22fc..
            ..c999111b222222222222c.
            .c2bb11199222ccccccc222f
            c22222222222c222cccfffff
            f22222222222442222ccc...
            .f222222222224442222c...
            ..ff2222222cffc44222c...
            ....fffffffcffffcccc....
            .........f2c2ffff.......
            .........fcc2ffff.......
            ..........ffffff........
            ........................
            """),
        -31,
        0)
    projectile.y = randint(0, scene.screen_height())
game.on_update_interval(1000, on_update_interval)

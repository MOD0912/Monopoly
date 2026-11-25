def run():
    import atexit
    import ursina as ur
    from ursina.shaders import unlit_shader

    from game import Main
    from board import Board
    from camera import Camera
    from ui import UI
    from dice import Dice

    ai_enabled = True
    try:
        from ai_service import AIService  # Use separate process for AI
    except Exception:
        ai_enabled = False

    app = ur.Ursina(fullscreen=True)

    if ai_enabled:
        ai_service = AIService()
        ai_service.start()
        atexit.register(ai_service.stop)

    ur.Entity(
        model="plane",
        scale=(20, 1, 20),
        color=ur.color.gray,
        position=(0, -0.1, 0),
        shader=unlit_shader,
    )

    ur.camera.position = (0, 10, -12.5)

    board = Board(scale=(8, 0.1, 8), texture=None, map="Map1")
    cam = Camera(board_instance=board)
    ui = UI()
    main = Main(board, cam, ui)

    dice = Dice(game_instance=main)
    main.set_dice(dice)

    for _ in range(1):
        main.spawn_piece("cube", texture="Bobux_r_bg")
        main.spawn_piece("cube", texture="mario-super-mario-64.gif")

    for p in main.players:
        ui.add_player_info(p)

    ur.window.exit_button.on_click_setter(main.display_gif)

    if ai_enabled:
        ai_prompt = "Guter Zug!"
        ai_service.predict(ai_prompt)
        ai_state = {"pending": True}

        def update():
            if not ai_state["pending"]:
                return
            result = ai_service.check_result()
            if result is None:
                return
            ai_state["pending"] = False
            print(f"AI Service Result: {result}")
            prompt, response = result
            print(f"Prompt: {prompt}")
            print(f"AI says: {response}")

        globals()["update"] = update

    ui.highlight_player(main.players[main.current_player])
    app.run()


if __name__ == "__main__":
    run()


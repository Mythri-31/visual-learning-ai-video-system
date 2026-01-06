from manim import *

class APIAuthExplainer(Scene):
    def construct(self):

        # -------- SCENE 1 --------
        title = Text("How API Authentication Works").scale(1.1)
        self.play(FadeIn(title))
        self.wait(3)
        self.play(FadeOut(title))

        # -------- SCENE 2 --------
        client = Rectangle(width=3, height=1.5).shift(LEFT * 4)
        server = Rectangle(width=3.5, height=1.5).shift(RIGHT * 4)

        client_label = Text("Client App").scale(0.45).move_to(client)
        server_label = Text("API Server").scale(0.45).move_to(server)

        self.play(Create(client), Write(client_label))
        self.play(Create(server), Write(server_label))
        self.wait(1)

        # -------- SCENE 3 --------
        arrow1 = Arrow(client.get_right(), server.get_left())
        request_text = Text("Request (No Auth)").scale(0.4).next_to(arrow1, UP)

        self.play(GrowArrow(arrow1), Write(request_text))
        self.wait(2)

        # -------- SCENE 4 --------
        # -------- SCENE 4 (FIXED) --------
        denied = Text("❌ Access Denied").scale(0.6).set_color(RED)
        denied.next_to(arrow1, DOWN)   # <-- THIS FIXES IT

        self.play(FadeIn(denied))
        self.wait(2)

        self.play(
            FadeOut(denied),
            FadeOut(arrow1),
            FadeOut(request_text)
        )



        # -------- SCENE 5 --------
        arrow2 = Arrow(client.get_right(), server.get_left())
        key_text = Text("API Key / Token 🔑").scale(0.4).next_to(arrow2, UP)

        self.play(GrowArrow(arrow2), Write(key_text))
        self.wait(2)

        # -------- SCENE 6 --------
        granted = Text("✅ Access Granted").scale(0.6).set_color(GREEN)
        granted.next_to(arrow2, DOWN, buff=0.3)

        self.play(FadeIn(granted))
        self.wait(3)


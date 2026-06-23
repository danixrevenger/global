import main as main

class PGInfo(main.Handler):
    def GET(self):
        html = main.render_pg_status()

        self.start()
        return main.html_encode(html)

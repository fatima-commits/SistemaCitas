from locust import HttpUser, between, task


class MeseroSimulado(HttpUser):
    wait_time = between(0.5, 1.5)

    def on_start(self):
        self.client.post("/login", data={"nombre_usuario": "mesero1", "contrasena": "1234"})
        self.client.post("/mesas/1/abrir", data={"comensales": "2"})
        self.client.post("/cuentas/1/ordenes")

    @task(3)
    def consultar_cuenta_y_menu(self):
        self.client.get("/cuentas/1")

    @task(1)
    def agregar_producto(self):
        self.client.post(
            "/cuentas/1/ordenes/1/productos",
            data={"id_producto": "1", "cantidad": "1", "nota": "carga"},
        )

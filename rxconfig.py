import reflex as rx

config = rx.Config(
    app_name="customer_management_app",
    plugins=[
        rx.plugins.SitemapPlugin(),
        rx.plugins.TailwindV4Plugin(),
    ]
)
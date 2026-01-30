"""Welcome to Reflex! This file outlines the steps to create a basic app."""

import reflex as rx


class Customer(rx.Model, table=True):  # ty:ignore[unsupported-base]
    """The customer model."""

    name: str
    email: str
    phone: str
    address: str


class State(rx.State):
    """The app state."""

    # Form fields
    name: str = ""
    email: str = ""
    phone: str = ""
    address: str = ""

    customers: list[Customer] = []  # noqa: RUF012

    def load_customers(self) -> None:
        """Load all customers from the database."""
        with rx.session() as session:
            self.customers = session.exec(Customer.select()).all()

    def add_customer(self) -> None:
        """Add a new customer to the database."""
        if self.name and self.email:
            with rx.session() as session:
                customer = Customer(
                    name=self.name,
                    email=self.email,
                    phone=self.phone,
                    address=self.address,
                )

                session.add(customer)
                session.commit()

            # Clear form fields
            self.name = ""
            self.email = ""
            self.phone = ""
            self.address = ""

            # Reload customers
            self.load_customers()

    def delete_customer(self, customer_id: int) -> None:
        """Delete a customer from the database."""
        with rx.session() as session:
            customer = session.get(Customer, customer_id)
            if customer:
                session.delete(customer)
                session.commit()

        # Reload customers
        self.load_customers()


def index() -> rx.Component:
    # Welcome Page (Index)
    return rx.container(
        rx.color_mode.button(position="top-right"),
        rx.vstack(
            rx.heading(
                "Customer Management", size="8", weight="bold", margin_bottom="2rem"
            ),
            rx.card(
                rx.vstack(
                    rx.heading("+ Add New Customer", size="5", weight="medium"),
                    rx.grid(
                        rx.input(
                            placeholder="Name ",
                            value=State.name,
                            on_change=State.set_name,  # ty:ignore[unresolved-attribute]
                            size="3",
                        ),
                        rx.input(
                            placeholder="Email ",
                            value=State.email,
                            on_change=State.set_email,  # ty:ignore[unresolved-attribute]
                            size="3",
                        ),
                        rx.input(
                            placeholder="Phone ",
                            value=State.phone,
                            on_change=State.set_phone,  # ty:ignore[unresolved-attribute]
                            size="3",
                        ),
                        rx.input(
                            placeholder="Address ",
                            value=State.address,
                            on_change=State.set_address,  # ty:ignore[unresolved-attribute]
                            size="3",
                        ),
                        columns="4",
                        spacing="4",
                        width="100%",
                    ),
                    rx.button(
                        "Add Customer",
                        on_click=State.add_customer,
                        size="3",
                        variant="solid",
                        color_scheme="blue",
                        witdth="auto",
                    ),
                    spacing="4",
                    width="100%",
                ),
                size="3",
                width="100%",
            ),
            width="100%",
            display="flex",
            justify_content="center",
            min_height="100vh",
            background="var(--gray-1)",
            on_mount=State.load_customers,
        ),
    )


app = rx.App()
app.add_page(index)

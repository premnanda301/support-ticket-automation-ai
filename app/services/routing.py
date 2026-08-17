from app.schemas import Category


DEPARTMENT_MAP = {
    Category.BILLING: "Finance",
    Category.TECHNICAL: "Engineering",
    Category.ACCOUNT: "Customer Success",
    Category.SALES: "Sales",
    Category.OTHER: "Support"
}


def assign_department(category: Category) -> str:
    """
    Assign a support department based on ticket category.
    """

    return DEPARTMENT_MAP.get(
        category,
        "Support"
    )

def validate_create_user(data):
    if not data or not isinstance(data,dict):
        return "enter valid data"

    required_fields=["name","email","password"]

    for field in required_fields:
        if field not in data:
            return f"{field} is required"

    for field,value in data.items():
        if not isinstance(value,str) or value.strip()=="":
            return f"Enter valid {field}"

    if not data["name"].replace(" ","").isalpha():
        return "Enter valid name"


    email=data["email"].strip()

    if email.count("@")!=1:
        return "Enter valid email"
    local,domain=email.split("@")
    if not local or not domain or "." not in domain:
        return "Enter valid email"
    if local.startswith(".") or local.endswith(".") or ".." in email:
        return "Enter valid email"
    if domain.startswith(".") or domain.endswith("."):
        return "Enter valid email"
    if " " in email:
        return "Enter valid email"

    if len(data["password"])<8:
        return "Password must be at least 8 characters long"

    return None

def validate_login_user(data):
    if not data or not isinstance(data,dict):
        return "Enter valid data"
    allowed_fields=["email","password"]
    for field in data:
        if field not in allowed_fields:
            return f"Invalid field:{field}"

    for field in allowed_fields:
        if field not in data:
            return f"Enter required {field}"
    for field,value in data.items():
        if not isinstance(value,str) or value.strip()=="":
            return f"Enter valid {field}"

    return None


def validate_update_user(data):
    if not data or not isinstance(data,dict):
        return "Enter valid data"
    allowed_fields=["name","email","password"]
    for field in data:
        if field not in allowed_fields:
            return f"Invalid field: {field}"
    for field,value in data.items():
        if not isinstance(value,str) or value.strip()=="":
            return f"Enter valid {field}"
    if "name" in data:
        if not data["name"].replace(" ","").isalpha():
            return "Enter valid name"
    if "email" in data:
        email=data["email"].strip()
        if email.count("@")!=1:
            return "Enter valid email"
        local,domain=email.split("@")
        if not local or not domain or "." not in domain:
            return "Enter valid email"
        if local.startswith(".") or local.endswith(".") or ".." in email:
            return "Enter valid email"
        if domain.startswith(".") or domain.endswith("."):
            return "Enter valid email"
        if " " in email:
            return "Enter valid email"
    if "password" in data:
        if len(data["password"])<8:
            return "Password must be 8 characters long"

    return None


def validate_create_category(data):
    if not data or not isinstance(data,dict):
        return "Enter valid data"
    if "name" not in data:
        return "name is required"
    if not isinstance(data["name"],str) or data["name"].strip()=="" or data["name"].strip().isdigit():
        return "Enter valid category name"
    if len(data["name"].strip())>100:
        return "Category name cannot exceed 100 characters"


    return None

def validate_update_category(data):
    if not data or not isinstance(data,dict):
        return "Enter valid data"
    allowed_field=["name"]
    for field in data:
        if field not in allowed_field:
            return f"Invalid field: {field}"
    for field,value in data.items():
        if not isinstance(value,str) or value.strip()=="" or value.strip().isdigit():
            return f"Enter valid category {field}"
        if len(value.strip())>100:
            return "Category name cannot exceed 100 characters"
    return None

def validate_create_product(data):
    if not data or not isinstance(data,dict):
        return "Enter valid data"
    required_fields=["name","stock","price","category_id"]
    for field in required_fields:
        if field not in data:
            return f"{field} is required"
    if not isinstance(data["name"],str) or data["name"].strip()=="" or data["name"].strip().isdigit():
        return "Enter valid product name"
    if len(data["name"].strip())>100:
        return "Product name cannot exceed 100 characters"
    if data["description"] is not None and not isinstance(data["description"],str):
        return "Enter valid product description"
    if isinstance(data["stock"],bool) or not isinstance(data["stock"],int) or data["stock"]<0:
        return "Enter valid stock quantity"
    if isinstance(data["price"],bool) or not isinstance(data["price"],(int,float)) or data["price"]<=0:
        return "Enter valid product price"
    if isinstance(data["category_id"],bool) or not isinstance(data["category_id"],int) or data["category_id"]<=0:
        return "Enter a valid category ID"
    return None

def validate_update_product(data):
    if not data or not isinstance(data,dict):
        return "Enter valid data"
    allowed_fields=["name","description","price","stock","category_id"]
    for field in data:
        if field not in allowed_fields:
            return f"Invalid field:{field}"
    if "name" in data:
        if not isinstance(data["name"], str) or data["name"].strip() == "" or data["name"].strip().isdigit():
            return "Enter valid product name"
        if len(data["name"].strip()) > 100:
            return "Product name cannot exceed 100 characters"

    if "description" in data:
        if data["description"] is not None and not isinstance(data["description"], str):
            return "Enter valid product description"

    if "price" in data:
        if isinstance(data["price"], bool) or not isinstance(data["price"], (int, float)) or data["price"] <= 0:
            return "Enter valid product price"

    if "stock" in data:
        if isinstance(data["stock"], bool) or not isinstance(data["stock"], int) or data["stock"] < 0:
            return "Enter valid stock quantity"

    if "category_id" in data:
        if isinstance(data["category_id"], bool) or not isinstance(data["category_id"], int) or data["category_id"] <= 0:
            return "Enter a valid category ID"

    return None

def validate_create_cart_item(data):
    if not data or not isinstance(data,dict):
        return "Enter valid data"

    required_fields=["product_id","quantity"]

    for field in required_fields:
        if field not in data:
            return f"{field} is required"
    if isinstance(data["product_id"],bool) or not isinstance(data["product_id"],int) or data["product_id"]<=0:
        return "Enter a valid product ID"
    if isinstance(data["quantity"],bool) or not isinstance(data["quantity"],int) or data["quantity"]<=0:
        return "Enter a valid quantity"

    return None

def validate_update_cart_item(data):
    if not data or not isinstance(data,dict):
        return "Enter valid data"
    allowed_fields=["quantity"]
    for field in data:
        if field not in allowed_fields:
            return f"Invalid  field:{field}"
    if "quantity" in data:
        if isinstance(data["quantity"],bool) or not isinstance(data["quantity"],int) or data["quantity"]<=0:
            return "Enter a valid quantity"
    return None

def validate_update_order(data):
    if not data or not isinstance(data,dict):
        return "Enter valid data"
    if "status" not in data:
        return "Status is required"
    if data["status"] not in ["pending","shipped","delivered"]:
        return "Invalid order status"

    return None



from django import template

register = template.Library()

@register.filter
def attr(obj, attr_name):
    """
    Ambil attribute object secara dinamis di template.
    Contoh di template:
    {{ row|attr:'site_name' }}
    """
    value = getattr(obj, attr_name, None)
    if value is None:
        return ""
    return value

@register.filter
def display(obj, field_name):
    """
    Ambil display value untuk field choices (get_FIELD_display)
    """
    method_name = f"get_{field_name}_display"
    method = getattr(obj, method_name, None)

    if callable(method):
        return method()

    return getattr(obj, field_name, "")
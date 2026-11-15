import importlib
import pkgutil

# Is folder ki har file apne aap import hoti hai. Isliye naya analyzer
# sirf file bana dene se register ho jaata hai, koi list update nahi karni.
for _m in pkgutil.iter_modules(__path__):
    if _m.name != "base":
        importlib.import_module(f"{__name__}.{_m.name}")
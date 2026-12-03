"""
أداة هندسية لحساب أقصى انحناء (Deflection) لعتبة بسيطة (Simply Supported Beam)
تحت تأثير حمل نقطي في المنتصف (Point Load at Midspan) - الهندسة الميكانيكية/الإنشائية.
"""

from typing import Optional


def validate_positive_input(value: float, field_name: str, max_value: Optional[float] = None) -> float:
    """
    تتحقق من أن القيمة أكبر من الصفر وضمن الحد الأقصى المسموح (إن وُجد).
    ترفع ValueError عند إدخال قيمة صفرية، سالبة، أو خارج الحدود.
    """
    if value <= 0:
        raise ValueError(f"قيمة '{field_name}' يجب أن تكون أكبر من الصفر (القيمة المدخلة: {value}).")
    if max_value is not None and value > max_value:
        raise ValueError(f"قيمة '{field_name}' ({value}) تتجاوز الحد الأقصى المسموح ({max_value}).")
    return value


def calculate_midspan_deflection(
    force_n: float,
    length_m: float,
    modulus_pa: float,
    inertia_m4: float,
    max_length_m: float = 100.0,
) -> float:
    """
    تحسب أقصى انحناء عند منتصف العتبة بوحدة المليمتر (mm).
    المعادلة: deflection_m = (F * L^3) / (48 * E * I)
    ثم التحويل من متر (m) إلى مليمتر (mm) بالضرب في 1000.
    """
    validate_positive_input(force_n, "الحمل النقطي F (N)")
    validate_positive_input(length_m, "طول العتبة L (m)", max_value=max_length_m)
    validate_positive_input(modulus_pa, "معامل المرونة E (Pa)")
    validate_positive_input(inertia_m4, "عزم القصور الذاتي I (m^4)")

    # تحويل الطول من متر إلى مليمتر لتسهيل قراءة الانحناء الهندسي
    deflection_m = (force_n * (length_m ** 3)) / (48.0 * modulus_pa * inertia_m4)
    return deflection_m * 1000.0


def run_known_cases() -> None:
    """تشغيل مثالين معروفَي الحل ومقارنة الناتج المتوقع مع ناتج البرنامج، بالإضافة لاختبار المدخلات الخاطئة."""
    # المثال 1: F = 4800 N, L = 2.0 m, E = 2e11 Pa, I = 1e-6 m^4
    # الحساب النظري: (4800 * 8) / (48 * 2e11 * 1e-6) = 0.004 m = 4.0000 mm
    out_1 = calculate_midspan_deflection(4800.0, 2.0, 2e11, 1e-6)
    print(f"المثال 1 (F=4800 N, L=2.0 m, E=2e11 Pa, I=1e-6 m^4) -> المتوقع: 4.0000 mm | ناتج البرنامج: {out_1:.4f} mm")

    # المثال 2: F = 9600 N, L = 1.0 m, E = 2e11 Pa, I = 1e-6 m^4
    # الحساب النظري: (9600 * 1) / (48 * 2e11 * 1e-6) = 0.001 m = 1.0000 mm
    out_2 = calculate_midspan_deflection(9600.0, 1.0, 2e11, 1e-6)
    print(f"المثال 2 (F=9600 N, L=1.0 m, E=2e11 Pa, I=1e-6 m^4) -> المتوقع: 1.0000 mm | ناتج البرنامج: {out_2:.4f} mm")

    # اختبار المدخلات الخاطئة (صفر / سالب / خارج الحدود)
    for label, args in [
        ("قيمة صفر", (0.0, 2.0, 2e11, 1e-6)),
        ("قيمة سالبة", (-1000.0, 2.0, 2e11, 1e-6)),
        ("خارج الحدود (L > 100 m)", (2000.0, 150.0, 2e11, 1e-6)),
    ]:
        try:
            calculate_midspan_deflection(*args)
        except ValueError as err:
            print(f"فحص [{label}] -> تم رفض الإدخال بنجاح: {err}")


def main() -> None:
    """تشغيل البرنامج تفاعلياً لقراءة قيم المستخدم وحساب الانحناء."""
    print("=== حاسبة أقصى انحناء لعتبة بسيطة ===")
    try:
        force_n = float(input("أدخل الحمل النقطي F (بالنيوتن N): "))
        length_m = float(input("أدخل طول العتبة L (بالمتر m، الحد الأقصى 100 m): "))
        modulus_pa = float(input("أدخل معامل المرونة E (بالباسكال Pa): "))
        inertia_m4 = float(input("أدخل عزم القصور الذاتي I (بـ m^4): "))

        result_mm = calculate_midspan_deflection(force_n, length_m, modulus_pa, inertia_m4)
        print(f"أقصى انحناء في المنتصف = {result_mm:.4f} mm")
    except ValueError as err:
        print(f"خطأ في المدخلات: {err}")


if __name__ == "__main__":
    run_known_cases()

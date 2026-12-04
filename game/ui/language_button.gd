extends Button

const LOCALES: PackedStringArray = ["en", "uk"]


func _pressed() -> void:
	var current: int = LOCALES.find(TranslationServer.get_locale().left(2))
	TranslationServer.set_locale(LOCALES[(current + 1) % LOCALES.size()])

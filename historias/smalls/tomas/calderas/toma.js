const TOMA={
 "nombre": "calderas", "estilo": "gouache", "narracion": "../smalls/narracion_smalls_es_v2.mp3", "guion": "../smalls/narracion_smalls_v2.txt", "inicio": 40.7, "fin": 50.28,
 "planos":{"calderas": 40.7, "familias": 43.56, "sombrero": 45.08, "brazos": 47.64, "igual": 48.92},
 "eventos":{
  "calderas_acerca":{"t": 42.02, "son": "fsh_corto_1", "db": -4},
  "familias_paso1":{"t": 43.76, "son": "paso_bota_madera_1", "db": -2},
  "familias_paso2":{"t": 44.12, "son": "paso_bota_madera_2", "db": -1},
  "familias_acerca":{"t": 44.3, "son": "fsh_corto_2", "db": -4},
  "familias_paso3":{"t": 44.48, "son": "paso_bota_madera_3", "db": 0},
  "sombrero_corte":{"t": 45.12, "son": "fsh_corto_3", "db": -3},
  "sombrero_ropa":{"t": 46.3, "son": "fsh_abrigo_1", "db": 3},
  "sombrero_sombrero":{"t": 46.66, "son": "sombrero_cae_1", "db": 2},
  "sombrero_golpe":{"t": 47.16, "son": "golpe_grave_1"},
  "brazos_corte":{"t": 47.68, "son": "fsh_corto_4", "db": -3},
  "brazos_cruza":{"t": 47.9, "son": "fsh_abrigo_2", "db": 2},
  "igual_corte":{"t": 48.96, "son": "fsh_corto_1", "db": -3}},
 "dibujo":{
  "calderas":{"pieza": "escena", "luz": "noche", "lugar": "cabina", "cosas": [{"quien": "robert", "en": [0, 0, -1.35], "vida": 2, "pose": {"brow": 0.5, "eye": 0.8, "px": 0}}, {"quien": "gigante", "en": [-0.85, 0, -1], "vida": 1, "pose": {"brow": 0.3, "eye": 0.85, "pitch": 0.05, "px": 0.4}, "giro": 0.9}, {"quien": "flaco", "en": [0.85, 0, -1], "vida": 3, "pose": {"brow": -0.5, "lift": 0.3, "eye": 0.95, "px": -0.4}, "giro": -0.9}], "camara": [[0, [0.5, 1.71, 2.6], [0.0, 1.068, -1], 1.05, 0.03], ["inicio", [0.25, 1.71, 1.667], [0.0, 1.227, -1], 1.05, 0, 0.4], [42.02, [-0.1, 1.71, 1.667], [0.0, 1.227, -1], 1.05, 0, 0.4]]},
  "familias":{"pieza": "escena", "luz": "noche", "lugar": "muelle", "cosas": [{"quien": "hannah", "en": [0, 0, -1.35], "vida": 2, "pose": {"brow": 0.3, "eye": 0.85, "pitch": 0.05, "px": 0}, "pasos": ["familias_paso1", "familias_paso2", "familias_paso3"], "bebe": true}, {"quien": "nina", "en": [-0.85, 0, -1], "vida": 1, "pose": {"brow": -0.8, "lift": 0.9, "eye": 1.15, "mouth": 7, "px": 0.4}, "pasos": ["familias_paso1", "familias_paso2", "familias_paso3"]}, {"quien": "viejo", "en": [0.85, 0, -1], "vida": 3, "pose": {"brow": -0.5, "lift": 0.3, "eye": 0.95, "px": -0.4}, "pasos": ["familias_paso1", "familias_paso2", "familias_paso3"]}], "camara": [[0, [-0.5, 1.485, 2.6], [0.0, 0.843, -1], 1.05, 0.03], ["inicio", [-0.25, 1.485, 1.667], [0.0, 1.002, -1], 1.05, 0, 0.4], [44.296, [0.1, 1.485, 1.667], [0.0, 1.002, -1], 1.05, 0, 0.4]]},
  "sombrero":{"pieza": "se_disfraza", "luz": "noche", "lugar": "cabina", "quien": "robert", "disfraz": "robertDisfraz", "ropa": "sombrero_ropa", "sombrero": "sombrero_sombrero", "golpe": "sombrero_golpe"},
  "brazos":{"pieza": "escena", "luz": "noche", "lugar": "cabina", "cosas": [{"quien": "robertDisfraz", "en": [0, 0, -1], "vida": 1, "pose": {"brow": 0.5, "eye": 0.8, "px": 0}, "claves": [["brazos_cruza-0.12", {"L": [0.155, 1.0, 0.265], "R": [-0.165, 1.03, 0.235]}, 0.24]]}], "camara": [[0, [-0.5, 1.53, 1.093], [0.0, 1.144, -1], 1.05, 0.03], ["inicio", [-0.25, 1.53, 0.55], [0.0, 1.236, -1], 1.05, 0, 0.4]]},
  "igual":{"pieza": "escena", "luz": "dia", "lugar": "cabina_sin_humo", "cosas": [{"quien": "capitan", "en": [0, 0, -1], "vida": 1, "pose": {"brow": 0.2, "eye": 0.8, "px": 0}, "cruzado": true}], "camara": [[0, [0.5, 1.53, 1.093], [0.0, 1.144, -1], 1.05, 0.03], ["inicio", [0.25, 1.53, 0.55], [0.0, 1.236, -1], 1.05, 0, 0.4]]}},
 "propuesta":{
  "calderas":{"frase": "A las tres de la mañana, encienden las calderas.", "ve": "De madrugada, Robert y dos hombres en la cabina; al decir «encienden», la cámara salta cerca entre el humo.", "por_que": "Marca la hora y el arranque del plan; el humo sugiere que las calderas ya trabajan. Robert aún va sin abrigo ni sombrero.", "falta": "Un cuarto de calderas con la puerta abierta y fuego naranja que ilumine las caras."},
  "familias":{"frase": "Recogen a las familias.", "ve": "En el muelle oscuro llegan Hannah con el bebé, la niña y un anciano.", "por_que": "Muestra a las familias que van a recoger.", "falta": "El barco junto al muelle con una rampa para subir, y la niña tomada de la mano de Hannah."},
  "sombrero":{"frase": "Entonces él se pone el sombrero del capitán", "ve": "Una tela cruza la pantalla, Robert queda con el abrigo y le cae el sombrero al decir «sombrero».", "por_que": "Es el momento clave del cambio; repite el disfraz de la apertura a propósito, porque ahora se cuenta cómo pasó.", "falta": ""},
  "brazos":{"frase": "y cruza los brazos,", "ve": "Robert, con abrigo y sombrero, cruza los brazos en la cabina.", "por_que": "La acción coincide con la palabra «cruza».", "falta": ""},
  "igual":{"frase": "igual que él.", "ve": "Un destello de día: el capitán en la misma cabina, con la misma pose y el mismo encuadre.", "por_que": "El corte de noche a día se lee como recuerdo y deja ver que Robert lo imita, sin decir que el capitán está a bordo esa noche.", "falta": "Un efecto de recuerdo, como bordes borrosos o color apagado, para que no parezca que el capitán está ahí."}},
 "ambientes":[{"son": "agua_puerto_bucle", "db": -20, "de": 40.7, "a": 48.92}, {"son": "motor_vapor_bucle", "db": -26, "de": 40.7, "a": 43.56}, {"son": "motor_vapor_bucle", "db": -26, "de": 45.08, "a": 48.92}, {"son": "puerto_dia_bucle", "db": -20, "de": 48.92, "a": 50.28}]
};

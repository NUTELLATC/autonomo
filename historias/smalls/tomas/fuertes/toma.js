const TOMA={
 "nombre": "fuertes",
 "estilo": "gouache",
 "narracion": "../smalls/narracion_smalls_es_v2.mp3",
 "guion": "../smalls/narracion_smalls_v2.txt",
 "inicio": 50.28,
 "fin": 63.34,
 "planos": {
  "fuertes": 50.28,
  "peor": 52.36,
  "ruegan": 53.64,
  "derecho": 55.74,
  "senal": 57.92,
  "rezan": 59.96,
  "pasan": 61.44
 },
 "eventos": {
  "peor_corte": {
   "t": 52.4,
   "son": "fsh_corto_1",
   "db": -3
  },
  "peor_frena": {
   "t": 52.86,
   "son": "golpe_grave_1",
   "db": 4
  },
  "ruegan_corte": {
   "t": 53.68,
   "son": "fsh_corto_3",
   "db": -3
  },
  "ruegan_acerca": {
   "t": 54.22,
   "son": "fsh_corto_2",
   "db": -4
  },
  "derecho_corte": {
   "t": 55.78,
   "son": "fsh_corto_1",
   "db": -3
  },
  "derecho_acerca": {
   "t": 56.86,
   "son": "fsh_corto_4",
   "db": -4
  },
  "senal_corte": {
   "t": 57.96,
   "son": "fsh_corto_2",
   "db": -3
  },
  "senal_jala": {
   "t": 58.18,
   "son": "silbato_vapor_1",
   "db": -2,
   "sostenido": true,
   "hasta": 58.62
  },
  "rezan_corte": {
   "t": 60.0,
   "son": "fsh_corto_3",
   "db": -3
  },
  "pasan_corte": {
   "t": 61.48,
   "son": "fsh_corto_1",
   "db": -3
  },
  "pasan_acerca": {
   "t": 62.24,
   "son": "fsh_corto_4",
   "db": -4
  }
 },
 "dibujo": {
  "fuertes": {
   "pieza": "vuelo",
   "luz": "noche",
   "mundo": "rumbo_al_fuerte",
   "acerca": [
    [
     50.74,
     1.35,
     0.2
    ],
    [
     51.48,
     0.9,
     0.18
    ],
    [
     51.76,
     1.4,
     0.18
    ]
   ]
  },
  "peor": {
   "pieza": "canon_asoma",
   "luz": "noche",
   "frena": "peor_frena",
   "acerca": [
    [
     "inicio",
     0.8,
     0.15
    ],
    [
     "peor_frena",
     1.45,
     0.14
    ],
    [
     53.25,
     1.15,
     0.2
    ]
   ]
  },
  "ruegan": {
   "pieza": "escena",
   "luz": "noche",
   "lugar": "cabina",
   "cosas": [
    {
     "quien": "robertDisfraz",
     "en": [
      0,
      0,
      -1.35
     ],
     "vida": 2,
     "pose": {
      "brow": 0.2,
      "eye": 0.8,
      "px": 0
     }
    },
    {
     "quien": "flaco",
     "en": [
      -0.85,
      0,
      -1
     ],
     "vida": 1,
     "pose": {
      "brow": -0.8,
      "lift": 0.9,
      "eye": 1.15,
      "mouth": 7,
      "px": 0.4
     },
     "habla": [
      53.82,
      55.4
     ],
     "giro": 0.9
    },
    {
     "quien": "barbon",
     "en": [
      0.85,
      0,
      -1
     ],
     "vida": 3,
     "pose": {
      "brow": -0.5,
      "lift": 0.3,
      "eye": 0.95,
      "px": -0.4
     },
     "habla": [
      54.32,
      55.4
     ],
     "giro": -0.9
    }
   ],
   "camara": [
    [
     0,
     [
      0.5,
      1.635,
      2.6
     ],
     [
      0.0,
      0.993,
      -1
     ],
     1.05,
     0.03
    ],
    [
     "inicio",
     [
      0.25,
      1.635,
      1.667
     ],
     [
      0.0,
      1.152,
      -1
     ],
     1.05,
     0,
     0.4
    ],
    [
     54.22,
     [
      -0.1,
      1.635,
      1.667
     ],
     [
      0.0,
      1.152,
      -1
     ],
     1.05,
     0,
     0.4
    ]
   ],
   "acerca": [
    [
     "inicio",
     0.8,
     0.2
    ],
    [
     54.32,
     1.12,
     0.18
    ],
    [
     55.04,
     0.85,
     0.18
    ]
   ]
  },
  "derecho": {
   "pieza": "escena",
   "luz": "noche",
   "lugar": "cabina_sin_humo",
   "cosas": [
    {
     "quien": "robertDisfraz",
     "en": [
      0,
      0,
      -1
     ],
     "vida": 1,
     "pose": {
      "brow": 0.3,
      "eye": 0.85,
      "pitch": 0.05,
      "px": 0
     }
    }
   ],
   "camara": [
    [
     0,
     [
      -0.5,
      1.53,
      0.35
     ],
     [
      0.0,
      1.27,
      -1
     ],
     1.05,
     0.03
    ],
    [
     "inicio",
     [
      -0.25,
      1.53,
      0.0
     ],
     [
      0.0,
      1.33,
      -1
     ],
     1.05,
     0,
     0.4
    ],
    [
     56.86,
     [
      0.1,
      1.53,
      -0.05
     ],
     [
      0.0,
      1.339,
      -1
     ],
     1.05,
     0,
     0.4
    ]
   ],
   "acerca": [
    [
     56.14,
     1.22,
     0.18
    ],
    [
     56.96,
     0.8,
     0.2
    ],
    [
     57.48,
     1.15,
     0.18
    ]
   ]
  },
  "senal": {
   "pieza": "jala_cuerda",
   "luz": "noche",
   "lugar": "cabina",
   "quien": "robertDisfraz",
   "jala": "senal_jala",
   "acerca": [
    [
     "senal_jala",
     1.22,
     0.15
    ],
    [
     58.62,
     0.8,
     0.25
    ],
    [
     59.3,
     1.1,
     0.2
    ]
   ]
  },
  "rezan": {
   "pieza": "escena",
   "luz": "vela",
   "lugar": "cuarto",
   "cosas": [
    {
     "quien": "hannah",
     "en": [
      0,
      0,
      -1
     ],
     "vida": 1,
     "pose": {
      "brow": -0.5,
      "lift": 0.3,
      "eye": 0.95,
      "px": 0
     },
     "bebe": true
    },
    {
     "quien": "nina",
     "en": [
      -0.46,
      0,
      -1
     ],
     "vida": 2,
     "pose": {
      "brow": -0.8,
      "lift": 0.9,
      "eye": 1.15,
      "mouth": 7,
      "px": 0.4
     },
     "giro": 0.9
    },
    {
     "objeto": "mesa",
     "medidas": [
      0.78,
      -0.35,
      0.1,
      3
     ]
    },
    {
     "objeto": "vela",
     "medidas": [
      0,
      0.78,
      -0.12
     ]
    }
   ],
   "camara": [
    [
     0,
     [
      -0.73,
      1.485,
      1.093
     ],
     [
      -0.23,
      1.099,
      -1
     ],
     1.05,
     0.03
    ],
    [
     "inicio",
     [
      -0.48,
      1.485,
      0.55
     ],
     [
      -0.23,
      1.192,
      -1
     ],
     1.05,
     0,
     0.4
    ]
   ],
   "acerca": [
    [
     "inicio",
     0.82,
     0.18
    ],
    [
     60.52,
     1.25,
     0.2
    ]
   ]
  },
  "pasan": {
   "pieza": "escena",
   "luz": "noche",
   "lugar": "cabina_sin_humo",
   "cosas": [
    {
     "quien": "robertDisfraz",
     "en": [
      0,
      0,
      -1.35
     ],
     "vida": 2,
     "pose": {
      "brow": 0.2,
      "eye": 0.8,
      "px": 0
     }
    },
    {
     "quien": "viejo",
     "en": [
      -0.85,
      0,
      -1
     ],
     "vida": 1,
     "pose": {
      "brow": -0.2,
      "lift": 0.6,
      "eye": 0.7,
      "mouth": 8,
      "px": 0.4
     },
     "giro": 0.9
    },
    {
     "quien": "gigante",
     "en": [
      0.85,
      0,
      -1
     ],
     "vida": 3,
     "pose": {
      "brow": -0.2,
      "lift": 0.6,
      "eye": 0.7,
      "mouth": 8,
      "px": -0.4
     },
     "giro": -0.9
    }
   ],
   "camara": [
    [
     0,
     [
      0.5,
      1.71,
      2.6
     ],
     [
      0.0,
      1.068,
      -1
     ],
     1.05,
     0.03
    ],
    [
     "inicio",
     [
      0.25,
      1.71,
      1.667
     ],
     [
      0.0,
      1.227,
      -1
     ],
     1.05,
     0,
     0.4
    ],
    [
     62.24,
     [
      -0.1,
      1.71,
      1.667
     ],
     [
      0.0,
      1.227,
      -1
     ],
     1.05,
     0,
     0.4
    ]
   ],
   "acerca": [
    [
     "inicio",
     0.8,
     0.15
    ],
    [
     62.08,
     1.12,
     0.18
    ],
    [
     62.58,
     0.85,
     0.2
    ]
   ]
  }
 },
 "propuesta": {
  "fuertes": {
   "frase": "Pasan un fuerte. Pasan otro.",
   "ve": "De noche, se ve de lejos el camino hacia el fuerte y la cámara baja.",
   "por_que": "Sitúa el paso por los fuertes. Las dos frases van en un solo plano porque cada una es muy corta.",
   "falta": "Un plano lateral del barco cruzando delante de un fuerte y luego de otro, para que se cuenten los dos."
  },
  "peor": {
   "frase": "Falta el peor.",
   "ve": "Un cañón enorme rueda hacia la cámara y frena justo en «peor».",
   "por_que": "Muestra la amenaza del último fuerte con un solo golpe visual.",
   "falta": "El fuerte grande saliendo de la niebla."
  },
  "ruegan": {
   "frase": "Sus hombres le ruegan que se aleje.",
   "ve": "Dos hombres asustados le hablan a Robert, uno de cada lado, y él no se mueve.",
   "por_que": "Se ve el ruego y, al mismo tiempo, que Robert no cede.",
   "falta": "Un gesto de súplica con las manos."
  },
  "derecho": {
   "frase": "Él sigue derecho, despacio.",
   "ve": "Cara de Robert bajo el sombrero, firme; la cámara se acerca en «despacio».",
   "por_que": "Su calma cuenta que sigue derecho y sin apurarse.",
   "falta": "Las manos en el timón."
  },
  "senal": {
   "frase": "Da la señal. Silencio.",
   "ve": "Robert jala la cuerda del silbato y sale vapor; después se queda esperando.",
   "por_que": "Es la señal, y la espera cubre el «Silencio».",
   "falta": "Que el silbato se corte en seco antes de «Silencio»."
  },
  "rezan": {
   "frase": "Las mujeres rezan.",
   "ve": "Hannah, con el bebé en brazos y la niña al lado, espera angustiada a la luz de una vela.",
   "por_que": "Muestra el miedo de las mujeres escondidas mientras esperan.",
   "falta": "Un gesto de rezar con los ojos cerrados y la bodega del barco."
  },
  "pasan": {
   "frase": "Por fin, los dejan pasar.",
   "ve": "En la cabina, los hombres se alivian junto a Robert, que sigue sereno.",
   "por_que": "El alivio cuenta que los dejaron pasar.",
   "falta": "El guardia del fuerte moviendo la antorcha para dejarlos pasar."
  }
 },
 "ambientes": [
  {
   "son": "agua_puerto_bucle",
   "db": -20,
   "de": 50.28,
   "a": 59.96
  },
  {
   "son": "motor_vapor_bucle",
   "db": -26,
   "de": 50.28,
   "a": 52.36
  },
  {
   "son": "motor_vapor_bucle",
   "db": -26,
   "de": 53.64,
   "a": 59.96
  },
  {
   "son": "madera_cruje_2",
   "db": -36,
   "de": 59.96,
   "a": 61.44
  },
  {
   "son": "agua_puerto_bucle",
   "db": -20,
   "de": 61.44,
   "a": 63.34
  },
  {
   "son": "motor_vapor_bucle",
   "db": -26,
   "de": 61.44,
   "a": 63.34
  }
 ]
};

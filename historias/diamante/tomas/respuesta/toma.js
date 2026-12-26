const TOMA={
 "nombre": "respuesta",
 "estilo": "gouache",
 "narracion": "../diamante/voz_diamante_mi_voz.mp3",
 "guion": "historias/diamante/guion.txt",
 "inicio": 22.06,
 "fin": 46.12,
 "destello": "aplauso_choca",
 "planos": {
  "vida": 22.06,
  "fuerza": 25.18,
  "peor": 28.26,
  "horno": 30.96,
  "cambio": 33.66,
  "esferas": 35.26,
  "extremos": 38.22,
  "aplauso": 41.14,
  "diamante": 43.38
 },
 "eventos": {
  "vida_cae": {
   "t": 24.26,
   "son": "madera_cruje_1",
   "db": 1
  },
  "fuerza_corte": {
   "t": 25.22,
   "son": "fsh_corto_1",
   "db": -3
  },
  "fuerza_aprieta": {
   "t": 25.44,
   "son": "carbon_cruje_1",
   "db": -5
  },
  "fuerza_suelta": {
   "t": 26.92,
   "son": "fsh_abrigo_1",
   "db": 2
  },
  "peor_corte": {
   "t": 28.3,
   "son": "fsh_corto_3",
   "db": -3
  },
  "peor_acerca": {
   "t": 29.64,
   "son": "fsh_corto_2",
   "db": -4
  },
  "horno_corte": {
   "t": 31.0,
   "son": "fsh_corto_4",
   "db": -3
  },
  "horno_calienta": {
   "t": 31.2,
   "son": "fsh_largo_1",
   "db": -2
  },
  "cambio_corte": {
   "t": 33.7,
   "son": "fsh_corto_2",
   "db": -3
  },
  "cambio_acerca": {
   "t": 34.48,
   "son": "fsh_corto_1",
   "db": -4
  },
  "esferas_corte": {
   "t": 35.3,
   "son": "fsh_corto_3",
   "db": -3
  },
  "esferas_vapor": {
   "t": 36.36,
   "son": "vapor_escape_1",
   "db": 1
  },
  "extremos_corte": {
   "t": 38.26,
   "son": "fsh_corto_4",
   "db": -3
  },
  "extremos_sube": {
   "t": 38.92,
   "son": "prensa_baja_1",
   "db": -5,
   "sostenido": true
  },
  "extremos_revienta": {
   "t": 40.0,
   "son": "vapor_escape_2",
   "db": 2
  },
  "aplauso_abre": {
   "t": 41.28,
   "son": "prensa_baja_2",
   "db": -6,
   "sostenido": true
  },
  "aplauso_choca": {
   "t": 41.78,
   "son": "choque_acero_1",
   "db": 5
  },
  "diamante_corte": {
   "t": 43.42,
   "son": "fsh_corto_1",
   "db": -3
  },
  "diamante_brilla": {
   "t": 44.44,
   "son": "brillo_cristal_1",
   "db": 2
  }
 },
 "dibujo": {
  "vida": {
   "pieza": "escena",
   "luz": "fria",
   "lugar": "gimnasio",
   "cosas": [
    {
     "quien": "ramonViejo",
     "en": [
      0,
      0,
      -0.9
     ],
     "giro": 1.95,
     "vida": 1,
     "pose": {
      "brow": 0.4,
      "eye": 0.7,
      "mouth": 2,
      "L": [
       -0.2,
       1.28,
       0.45
      ],
      "R": [
       0.2,
       1.28,
       0.45
      ],
      "Lg": 0,
      "Rg": 0,
      "sent": 0
     },
     "claves": [
      [
       22.45,
       {
        "sent": 1
       },
       0.35
      ],
      [
       23.0,
       {
        "sent": 0
       },
       0.35
      ],
      [
       23.45,
       {
        "sent": 1
       },
       0.35
      ],
      [
       23.9,
       {
        "sent": 0
       },
       0.3
      ],
      [
       "vida_cae",
       {
        "sent": 1,
        "mouth": 3
       },
       0.4
      ]
     ]
    }
   ],
   "camara": [
    [
     0,
     [
      0.45,
      1.15,
      1.25
     ],
     [
      0,
      0.95,
      -0.9
     ],
     1.05,
     0.03
    ],
    [
     "inicio",
     [
      0.2,
      1.08,
      1.05
     ],
     [
      0,
      0.92,
      -0.9
     ],
     1.05,
     0,
     0.4
    ],
    [
     "vida_cae",
     [
      -0.1,
      0.95,
      0.65
     ],
     [
      0,
      0.85,
      -0.9
     ],
     1.05,
     0,
     0.3
    ]
   ]
  },
  "fuerza": {
   "pieza": "aprieta_carbon",
   "luz": "blanca",
   "lugar": "laboratorio_con_carbon",
   "quien": "ramonViejo",
   "aprieta": "fuerza_aprieta",
   "suelta": "fuerza_suelta"
  },
  "peor": {
   "pieza": "escena",
   "luz": "blanca",
   "lugar": "laboratorio_con_carbon",
   "cosas": [
    {
     "quien": "ramonViejo",
     "en": [
      -0.46,
      0,
      -1
     ],
     "vida": 1,
     "pose": {
      "brow": -0.7,
      "lift": 0.3,
      "eye": 0.6,
      "par": 0.35,
      "mouth": 2,
      "pitch": -0.38,
      "py": 0.7,
      "px": 0
     },
     "claves": [
      [
       28.44,
       {
        "hom": 1.1,
        "drop": -16,
        "pitch": 0.04
       },
       0.34
      ],
      [
       28.86,
       {
        "hom": -1.0,
        "drop": 52,
        "pitch": -0.36,
        "eye": 0.42,
        "par": 0.35,
        "brow": -0.8,
        "mouth": 7
       },
       0.36
      ],
      [
       29.46,
       {
        "yaw": -0.18,
        "mouth": 2
       },
       0.4
      ]
     ]
    },
    {
     "quien": "doctora",
     "en": [
      0.46,
      0,
      -1
     ],
     "vida": 2,
     "pose": {
      "brow": -0.5,
      "lift": 0.3,
      "eye": 0.95,
      "px": -0.4
     },
     "claves": [
      [
       28.61,
       {
        "yaw": -0.42
       },
       0.24
      ],
      [
       28.85,
       {
        "yaw": 0.42
       },
       0.24
      ],
      [
       29.09,
       {
        "yaw": -0.42
       },
       0.24
      ],
      [
       29.33,
       {
        "yaw": 0.42
       },
       0.24
      ],
      [
       29.57,
       {
        "yaw": -0.42
       },
       0.24
      ],
      [
       29.81,
       {
        "yaw": 0.0
       },
       0.24
      ]
     ],
     "giro": -0.9
    }
   ],
   "camara": [
    [
     0,
     [
      0.5,
      1.53,
      1.495
     ],
     [
      0.0,
      1.076,
      -1
     ],
     1.05,
     0.03
    ],
    [
     "inicio",
     [
      0.25,
      1.53,
      0.848
     ],
     [
      0.0,
      1.186,
      -1
     ],
     1.05,
     0,
     0.4
    ],
    [
     29.645,
     [
      -0.1,
      1.53,
      0.848
     ],
     [
      0.0,
      1.186,
      -1
     ],
     1.05,
     0,
     0.4
    ]
   ]
  },
  "horno": {
   "pieza": "carbon_al_rojo",
   "luz": "fuego",
   "calienta": "horno_calienta"
  },
  "cambio": {
   "pieza": "escena",
   "luz": "blanca",
   "lugar": "laboratorio",
   "cosas": [
    {
     "quien": "doctora",
     "en": [
      0.46,
      0,
      -1
     ],
     "vida": 1,
     "pose": {
      "brow": 0.3,
      "eye": 0.85,
      "pitch": 0.05,
      "px": 0
     },
     "claves": [
      [
       34.14,
       {
        "L": [
         -0.695,
         1.27,
         0.19
        ],
        "Lg": 4,
        "yaw": -0.35,
        "brow": 0.7
       },
       0.22
      ],
      [
       34.75,
       {
        "L": [
         -0.619,
         1.27,
         0.166
        ]
       },
       0.16
      ],
      [
       34.95,
       {
        "L": [
         -0.714,
         1.27,
         0.196
        ],
        "yaw": 0.12
       },
       0.18
      ]
     ]
    },
    {
     "quien": "ramonViejo",
     "en": [
      -0.46,
      0,
      -1
     ],
     "vida": 2,
     "pose": {
      "brow": 0.3,
      "eye": 0.85,
      "pitch": 0.05,
      "px": 0.4
     },
     "claves": [
      [
       34.01,
       {
        "pitch": -0.3
       },
       0.24
      ],
      [
       34.25,
       {
        "pitch": 0.3
       },
       0.24
      ],
      [
       34.49,
       {
        "pitch": -0.3
       },
       0.24
      ],
      [
       34.73,
       {
        "pitch": 0.3
       },
       0.24
      ],
      [
       34.97,
       {
        "pitch": -0.3
       },
       0.24
      ]
     ],
     "giro": 0.9
    }
   ],
   "camara": [
    [
     0,
     [
      0.5,
      1.53,
      1.495
     ],
     [
      0.0,
      1.076,
      -1
     ],
     1.05,
     0.03
    ],
    [
     "inicio",
     [
      0.25,
      1.53,
      0.848
     ],
     [
      0.0,
      1.186,
      -1
     ],
     1.05,
     0,
     0.4
    ],
    [
     34.48,
     [
      -0.1,
      1.53,
      0.848
     ],
     [
      0.0,
      1.186,
      -1
     ],
     1.05,
     0,
     0.4
    ]
   ]
  },
  "esferas": {
   "pieza": "muestra_esferas",
   "luz": "blanca",
   "lugar": "laboratorio",
   "quien": "ramonViejo",
   "vapor": "esferas_vapor"
  },
  "extremos": {
   "pieza": "medidor_al_maximo",
   "luz": "blanca",
   "lugar": "laboratorio",
   "quien": "doctora",
   "sube": "extremos_sube",
   "revienta": "extremos_revienta"
  },
  "aplauso": {
   "pieza": "chocan_esferas",
   "luz": "blanca",
   "lugar": "laboratorio",
   "quien": "ramonViejo",
   "abre": "aplauso_abre",
   "choca": "aplauso_choca"
  },
  "diamante": {
   "pieza": "aparece_diamante",
   "luz": "blanca",
   "lugar": "laboratorio",
   "quien": "doctora",
   "brilla": "diamante_brilla"
  }
 },
 "propuesta": {
  "vida": {
   "frase": "Pero aunque pasaras toda tu vida haciendo sentadillas,",
   "ve": "Ramón, ya con 75 años, intenta subir la barra, tiembla y se vuelve a hundir.",
   "por_que": "Muestra toda una vida de sentadillas y que ya de viejo sigue sin bastar.",
   "falta": ""
  },
  "fuerza": {
   "frase": "no generarías ni de cerca la presión suficiente.",
   "ve": "Ramón viejo aprieta el carbón con todas sus fuerzas, abre las manos y sigue igual.",
   "por_que": "Se ve que su presión no alcanza ni de cerca.",
   "falta": ""
  },
  "peor": {
   "frase": "Y para empeorar las cosas, necesitarías temperaturas",
   "ve": "Ramón viejo suspira abatido y la doctora niega con la cabeza, muy seria.",
   "por_que": "Anuncia que las cosas van a empeorar.",
   "falta": ""
  },
  "horno": {
   "frase": "de unos 2,500 grados Fahrenheit.",
   "ve": "De cerca, el carbón dentro del horno pasa de negro a naranja brillante.",
   "por_que": "Enseña la temperatura extrema justo al decir la cifra.",
   "falta": ""
  },
  "cambio": {
   "frase": "Así que, en su lugar,",
   "ve": "La doctora señala hacia un lado y Ramón viejo asiente, decidido.",
   "por_que": "Marca que se propone otra solución.",
   "falta": ""
  },
  "esferas": {
   "frase": "necesitarías un par de BBL hidráulicos industriales,",
   "ve": "Ramón viejo, vestido, presenta las dos esferas de acero con pistones sujetas con arnés, y sale vapor.",
   "por_que": "Presenta los BBL hidráulicos industriales.",
   "falta": ""
  },
  "extremos": {
   "frase": "capaces de generar presión y calor extremos,",
   "ve": "La aguja salta al máximo, el vidrio se raja, sale vapor y la doctora se echa atrás.",
   "por_que": "Cuenta que por fin hay presión y calor extremos.",
   "falta": ""
  },
  "aplauso": {
   "frase": "que te permitan aplaudir un pedazo de carbono",
   "ve": "Las esferas se separan y chocan sobre el carbón con un destello blanco y humo.",
   "por_que": "El golpe cae justo en la palabra aplaudir.",
   "falta": ""
  },
  "diamante": {
   "frase": "hasta convertirlo en un diamante.",
   "ve": "Se va el humo, queda un diamante que gira y brilla, y la doctora asiente apenas.",
   "por_que": "Cierra con el resultado al decir diamante.",
   "falta": ""
  }
 },
 "ambientes": [
  {
   "son": "laboratorio_bucle",
   "db": -30,
   "de": 22.06,
   "a": 30.96
  },
  {
   "son": "horno_bucle",
   "db": -22,
   "de": 30.96,
   "a": 33.66
  },
  {
   "son": "laboratorio_bucle",
   "db": -30,
   "de": 33.66,
   "a": 46.12
  }
 ]
};

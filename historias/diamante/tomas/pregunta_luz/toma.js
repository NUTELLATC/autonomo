const TOMA={
 "nombre": "pregunta_luz",
 "estilo": "contraluz",
 "narracion": "../diamante/voz_diamante_mi_voz.mp3",
 "guion": "historias/diamante/guion.txt",
 "inicio": -0.06,
 "fin": 22.06,
 "planos": {
  "reto": -0.06,
  "concentracion": 2.38,
  "carbono": 4.04,
  "prensa": 6.76,
  "impacto": 9.82,
  "suposicion": 11.18,
  "medidor": 13.2,
  "cifra": 15.12,
  "desanimo": 17.38,
  "decision": 18.78,
  "sentadilla": 20.34
 },
 "eventos": {
  "reto_acerca": {
   "t": 1.14,
   "son": "fsh_corto_1",
   "db": -4
  },
  "concentracion_corte": {
   "t": 2.42,
   "son": "fsh_corto_3",
   "db": -3
  },
  "concentracion_acerca": {
   "t": 3.19,
   "son": "fsh_corto_2",
   "db": -4
  },
  "carbono_corte": {
   "t": 4.08,
   "son": "fsh_corto_1",
   "db": -3
  },
  "carbono_acerca": {
   "t": 5.36,
   "son": "fsh_corto_4",
   "db": -4
  },
  "prensa_corte": {
   "t": 6.8,
   "son": "fsh_corto_2",
   "db": -3
  },
  "prensa_baja": {
   "t": 7.14,
   "son": "prensa_baja_1",
   "db": -4,
   "sostenido": true
  },
  "prensa_aplasta": {
   "t": 8.14,
   "son": "carbon_cruje_1",
   "db": 4
  },
  "impacto_corte": {
   "t": 9.86,
   "son": "fsh_corto_3",
   "db": -3
  },
  "suposicion_corte": {
   "t": 11.22,
   "son": "fsh_corto_1",
   "db": -3
  },
  "suposicion_acerca": {
   "t": 12.19,
   "son": "fsh_corto_4",
   "db": -4
  },
  "suposicion_cruza1": {
   "t": 12.46,
   "son": "fsh_abrigo_1",
   "db": 2
  },
  "medidor_corte": {
   "t": 13.24,
   "son": "fsh_corto_2",
   "db": -3
  },
  "medidor_marca": {
   "t": 13.6,
   "son": "pistola_amartillar_1",
   "db": -5,
   "tono": 1.5
  },
  "cifra_corte": {
   "t": 15.16,
   "son": "fsh_corto_4",
   "db": -3
  },
  "cifra_acerca": {
   "t": 16.0,
   "son": "fsh_corto_3",
   "db": -4
  },
  "desanimo_corte": {
   "t": 17.42,
   "son": "fsh_corto_1",
   "db": -3
  },
  "decision_corte": {
   "t": 18.82,
   "son": "fsh_corto_3",
   "db": -3
  },
  "decision_acerca": {
   "t": 19.54,
   "son": "fsh_corto_2",
   "db": -4
  },
  "sentadilla_corte": {
   "t": 20.38,
   "son": "fsh_corto_4",
   "db": -3
  },
  "sentadilla_sube": {
   "t": 21.1,
   "son": "pesas_metal_1",
   "db": 2
  }
 },
 "dibujo": {
  "reto": {
   "pieza": "escena",
   "luz": "blanca",
   "lugar": "laboratorio_con_carbon",
   "cosas": [
    {
     "quien": "doctora",
     "en": [
      0.95,
      0,
      -2.1
     ],
     "vida": 2,
     "pose": {
      "brow": 0.2,
      "eye": 0.8,
      "px": -0.4
     },
     "claves": [
      [
       0.82,
       {
        "yaw": 0.2,
        "ade": 0.05,
        "drop": 14,
        "tilt": -0.05
       },
       0.32
      ],
      [
       1.72,
       {
        "yaw": -0.06,
        "drop": 0,
        "ade": 0.02
       },
       0.4
      ]
     ],
     "giro": -0.9
    },
    {
     "quien": "ramon",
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
     },
     "claves": [
      [
       0.16,
       {
        "sent": 0.58,
        "L": [
         -0.4,
         0.95,
         0.34
        ],
        "R": [
         0.4,
         0.95,
         0.34
        ],
        "Lg": 0,
        "Rg": 0,
        "hom": 0.5
       },
       0.26
      ],
      [
       0.69,
       {
        "sent": 0.44,
        "yaw": 0.1
       },
       0.3
      ],
      [
       1.11,
       {
        "sent": 0.6,
        "yaw": -0.1
       },
       0.3
      ],
      [
       1.53,
       {
        "sent": 0.44,
        "yaw": 0.1
       },
       0.3
      ],
      [
       1.95,
       {
        "sent": 0.6,
        "yaw": -0.1
       },
       0.3
      ]
     ]
    }
   ],
   "camara": [
    [
     0,
     [
      0.5,
      1.53,
      2.105
     ],
     [
      0.0,
      0.972,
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
      1.3
     ],
     [
      0.0,
      1.109,
      -1
     ],
     1.05,
     0,
     0.4
    ],
    [
     1.14,
     [
      -0.1,
      1.53,
      0.794
     ],
     [
      0.0,
      1.195,
      -1
     ],
     1.05,
     0,
     0.4
    ]
   ]
  },
  "concentracion": {
   "pieza": "escena",
   "luz": "blanca",
   "lugar": "laboratorio_con_carbon",
   "cosas": [
    {
     "quien": "ramon",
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
     "claves": [
      [
       2.45,
       {
        "R": [
         0.17,
         1.66,
         0.2
        ],
        "Rg": 1,
        "Ra": -0.5,
        "sweat": 1,
        "eye": 0.5,
        "pitch": 0.06
       },
       0.24
      ],
      [
       2.82,
       {
        "R": [
         -0.09,
         1.66,
         0.22
        ]
       },
       0.3
      ],
      [
       3.25,
       {
        "R": [
         0.38,
         0.8,
         0.12
        ],
        "Ra": 0,
        "Rg": 0,
        "eye": 0.8,
        "sweat": 0.6
       },
       0.26
      ]
     ]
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
     3.193,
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
   ]
  },
  "carbono": {
   "pieza": "escena",
   "luz": "blanca",
   "lugar": "laboratorio_con_carbon",
   "cosas": [
    {
     "quien": "doctora",
     "en": [
      0,
      0,
      -1
     ],
     "vida": 1,
     "pose": {
      "brow": 0.5,
      "eye": 0.8,
      "px": 0
     },
     "claves": [
      [
       5.3,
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
       5.91,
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
       6.11,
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
    }
   ],
   "camara": [
    [
     0,
     [
      0.2,
      1.5,
      1.363
     ],
     [
      -0.3,
      1.068,
      -1
     ],
     1.05,
     0.03
    ],
    [
     "inicio",
     [
      -0.05,
      1.5,
      0.75
     ],
     [
      -0.3,
      1.172,
      -1
     ],
     1.05,
     0,
     0.4
    ],
    [
     5.36,
     [
      -0.4,
      1.5,
      0.5
     ],
     [
      -0.3,
      1.215,
      -1
     ],
     1.05,
     0,
     0.4
    ]
   ]
  },
  "prensa": {
   "pieza": "prensa_aplasta",
   "luz": "blanca",
   "lugar": "laboratorio_con_carbon",
   "baja": "prensa_baja",
   "aplasta": "prensa_aplasta"
  },
  "impacto": {
   "pieza": "escena",
   "luz": "blanca",
   "lugar": "laboratorio",
   "cosas": [
    {
     "quien": "ramon",
     "en": [
      0,
      0,
      -1
     ],
     "vida": 1,
     "pose": {
      "brow": -0.8,
      "lift": 0.9,
      "eye": 1.15,
      "mouth": 7,
      "px": 0
     },
     "claves": [
      [
       10.28,
       {
        "drop": -34,
        "hom": 1.4,
        "ade": -0.06,
        "eye": 1.25,
        "brow": -0.8,
        "lift": 0.9,
        "mouth": 7,
        "L": [
         -0.3,
         1.16,
         0.28
        ],
        "R": [
         0.3,
         1.16,
         0.28
        ],
        "Lg": 1,
        "Rg": 1
       },
       0.15
      ],
      [
       10.68,
       {
        "drop": 18,
        "hom": 0.6,
        "yaw": -0.14
       },
       0.28
      ]
     ]
    }
   ],
   "camara": [
    [
     0,
     [
      0.5,
      1.53,
      1.093
     ],
     [
      0.0,
      1.144,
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
      0.55
     ],
     [
      0.0,
      1.236,
      -1
     ],
     1.05,
     0,
     0.4
    ]
   ]
  },
  "suposicion": {
   "pieza": "escena",
   "luz": "blanca",
   "lugar": "laboratorio",
   "cosas": [
    {
     "quien": "doctora",
     "en": [
      -0.46,
      0,
      -1
     ],
     "vida": 1,
     "pose": {
      "brow": 0.2,
      "eye": 0.8,
      "px": 0.4
     },
     "claves": [
      [
       12.2,
       {
        "R": [
         0.398,
         1.27,
         0.505
        ],
        "Rg": 4,
        "yaw": 0.35,
        "brow": 0.7
       },
       0.22
      ],
      [
       12.81,
       {
        "R": [
         0.369,
         1.27,
         0.431
        ]
       },
       0.16
      ],
      [
       13.01,
       {
        "R": [
         0.405,
         1.27,
         0.524
        ],
        "yaw": -0.12
       },
       0.18
      ]
     ],
     "giro": 0.9
    },
    {
     "quien": "ramon",
     "en": [
      0.46,
      0,
      -1
     ],
     "vida": 2,
     "pose": {
      "brow": 0.5,
      "eye": 0.8,
      "px": 0
     },
     "claves": [
      [
       "suposicion_cruza1-0.12",
       {
        "L": [
         0.155,
         1.0,
         0.265
        ],
        "R": [
         -0.165,
         1.03,
         0.235
        ]
       },
       0.24
      ]
     ]
    }
   ],
   "camara": [
    [
     0,
     [
      -0.5,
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
      -0.25,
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
     12.191,
     [
      0.1,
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
  "medidor": {
   "pieza": "medidor",
   "luz": "blanca",
   "lugar": "laboratorio",
   "quien": "doctora",
   "marca": "medidor_marca"
  },
  "cifra": {
   "pieza": "escena",
   "luz": "blanca",
   "lugar": "laboratorio_con_carbon",
   "cosas": [
    {
     "quien": "doctora",
     "en": [
      -0.95,
      0,
      -2.1
     ],
     "vida": 2,
     "pose": {
      "brow": 0.5,
      "eye": 0.8,
      "px": 0.4
     },
     "claves": [
      [
       15.92,
       {
        "yaw": 0.2,
        "ade": 0.05,
        "drop": 14,
        "tilt": -0.05
       },
       0.32
      ],
      [
       16.82,
       {
        "yaw": -0.06,
        "drop": 0,
        "ade": 0.02
       },
       0.4
      ]
     ],
     "giro": 0.9
    },
    {
     "quien": "ramon",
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
     "claves": [
      [
       15.34,
       {
        "sent": 0.58,
        "L": [
         -0.4,
         0.95,
         0.34
        ],
        "R": [
         0.4,
         0.95,
         0.34
        ],
        "Lg": 0,
        "Rg": 0,
        "hom": 0.5
       },
       0.26
      ],
      [
       15.87,
       {
        "sent": 0.44,
        "yaw": 0.1
       },
       0.3
      ],
      [
       16.29,
       {
        "sent": 0.6,
        "yaw": -0.1
       },
       0.3
      ],
      [
       16.71,
       {
        "sent": 0.44,
        "yaw": 0.1
       },
       0.3
      ],
      [
       17.13,
       {
        "sent": 0.6,
        "yaw": -0.1
       },
       0.3
      ]
     ]
    }
   ],
   "camara": [
    [
     0,
     [
      -0.5,
      1.53,
      2.105
     ],
     [
      0.0,
      0.972,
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
      1.3
     ],
     [
      0.0,
      1.109,
      -1
     ],
     1.05,
     0,
     0.4
    ],
    [
     16.0,
     [
      0.1,
      1.53,
      0.794
     ],
     [
      0.0,
      1.195,
      -1
     ],
     1.05,
     0,
     0.4
    ]
   ]
  },
  "desanimo": {
   "pieza": "escena",
   "luz": "blanca",
   "lugar": "laboratorio",
   "cosas": [
    {
     "quien": "ramon",
     "en": [
      0,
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
       17.56,
       {
        "hom": 1.1,
        "drop": -16,
        "pitch": 0.04
       },
       0.34
      ],
      [
       18.06,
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
      ]
     ]
    }
   ],
   "camara": [
    [
     0,
     [
      0.5,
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
      0.25,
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
    ]
   ]
  },
  "decision": {
   "pieza": "escena",
   "luz": "fria",
   "lugar": "gimnasio",
   "cosas": [
    {
     "quien": "ramon",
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
     },
     "claves": [
      [
       18.98,
       {
        "tilt": -0.3,
        "hom": 0.6,
        "eye": 0.4
       },
       0.26
      ],
      [
       19.4,
       {
        "tilt": 0.3
       },
       0.26
      ],
      [
       19.83,
       {
        "tilt": 0,
        "hom": 0.2,
        "brow": 1,
        "eye": 0.72,
        "ade": 0.06,
        "drop": 10
       },
       0.2
      ]
     ]
    }
   ],
   "camara": [
    [
     0,
     [
      -0.5,
      1.53,
      1.093
     ],
     [
      0.0,
      1.144,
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
      0.55
     ],
     [
      0.0,
      1.236,
      -1
     ],
     1.05,
     0,
     0.4
    ],
    [
     19.538,
     [
      0.1,
      1.53,
      0.209
     ],
     [
      0.0,
      1.294,
      -1
     ],
     1.05,
     0,
     0.4
    ]
   ]
  },
  "sentadilla": {
   "pieza": "levanta_pesas",
   "luz": "fria",
   "lugar": "gimnasio",
   "quien": "ramon",
   "baja": 20.42,
   "sube": "sentadilla_sube"
  }
 },
 "propuesta": {
  "reto": {
   "frase": "¿Qué tan duro tendrías que aplaudir con las nalgas",
   "ve": "Ramón se agacha como atleta, de espaldas al carbón, mientras la doctora observa muy seria.",
   "por_que": "Presenta la pregunta: Ramón se prepara para aplaudir con total seriedad.",
   "falta": ""
  },
  "concentracion": {
   "frase": "para crear un diamante?",
   "ve": "Primer plano de Ramón, muy concentrado, secándose el sudor de la frente.",
   "por_que": "Muestra lo difícil que es la meta de crear un diamante.",
   "falta": ""
  },
  "carbono": {
   "frase": "Bueno, para convertir carbono en diamante,",
   "ve": "La doctora señala el pedazo de carbón con gesto de profesora.",
   "por_que": "La voz empieza a explicar cómo el carbono se vuelve diamante.",
   "falta": ""
  },
  "prensa": {
   "frase": "normalmente necesitas unas 750,000",
   "ve": "La prensa verde baja y aplasta el carbón; todo tiembla y salta polvo.",
   "por_que": "Las 750,000 libras de presión se ven como un aplastamiento enorme.",
   "falta": ""
  },
  "impacto": {
   "frase": "libras de presión.",
   "ve": "Ramón se sobresalta al ver tanta presión.",
   "por_que": "Reacciona a la cifra justo cuando la voz dice «presión».",
   "falta": ""
  },
  "suposicion": {
   "frase": "Pero suponiendo que tus nalgas pudieran",
   "ve": "La doctora señala a Ramón, que cruza los brazos muy serio.",
   "por_que": "La voz plantea la suposición sobre lo que Ramón podría generar.",
   "falta": ""
  },
  "medidor": {
   "frase": "generar diez libras de presión,",
   "ve": "La aguja casi no se mueve de cero y la doctora niega con la cabeza.",
   "por_que": "Diez libras de presión no son casi nada.",
   "falta": ""
  },
  "cifra": {
   "frase": "tendrías que aplaudir 75,000",
   "ve": "Ramón vuelve a agacharse para intentarlo y la cámara salta más cerca al oír la cifra.",
   "por_que": "Las 75,000 veces caen sobre él como una exigencia enorme.",
   "falta": ""
  },
  "desanimo": {
   "frase": "veces más duro.",
   "ve": "Primer plano de Ramón bajando la mirada con un suspiro.",
   "por_que": "Entiende que está muy lejos de lograrlo.",
   "falta": ""
  },
  "decision": {
   "frase": "Así que, naturalmente,",
   "ve": "Ya en el gimnasio, Ramón mueve el cuello, decidido a entrenar.",
   "por_que": "Marca el cambio: naturalmente, decide ponerse más fuerte.",
   "falta": ""
  },
  "sentadilla": {
   "frase": "intentas ponerlas más fuertes.",
   "ve": "Ramón hace una sentadilla con una barra enorme y sube con fuerza.",
   "por_que": "Muestra cómo intenta poner sus nalgas más fuertes.",
   "falta": ""
  }
 },
 "ambientes": [
  {
   "son": "laboratorio_bucle",
   "db": -30,
   "de": -0.06,
   "a": 22.06
  }
 ]
};

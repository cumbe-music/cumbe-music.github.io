// Los soneros (letras del repertorio) viven ahora en Kuisi.
// Esta lista solo sirve para que los enlaces viejos, /soneros/<slug>, lleven a la misma canción allá.
// kuisi: el código de la canción en Kuisi (/es/obras/<código>); sin él, el enlace lleva a la portada de Kuisi.
export const KUISI = 'https://kuisi.net';

export interface Sonero {
  slug: string;
  title: string;
  kuisi?: string;
}

export const soneros: Sonero[] = [
  { slug: 'el-pescador', title: 'El Pescador', kuisi: 'el-pescador' },
  { slug: 'currura', title: 'Currura', kuisi: 'currura' },
  { slug: 'la-celestina', title: 'La Celestina', kuisi: 'la-celestina' },
  { slug: 'sabor-a-gaita', title: 'Sabor a Gaita', kuisi: 'sabor-a-gaita' },
  { slug: 'mi-suspiro', title: 'Mí Suspiro', kuisi: 'mi-suspiro' },
  { slug: 'campo-alegre', title: 'Campo Alegre', kuisi: 'campo-alegre' },
  { slug: 'la-ripia', title: 'La Ripiá', kuisi: 'la-ripia' },
  { slug: 'la-morenita', title: 'La Morenita', kuisi: 'la-morenita' },
  { slug: 'el-corcovado', title: 'El Corcovado', kuisi: 'el-corcovado' },
  { slug: 'el-son-del-diablo', title: 'El Son del Diablo', kuisi: 'el-son-del-diablo' },
  { slug: 'el-favorito', title: 'El Favorito', kuisi: 'el-favorito' },
  { slug: 'el-magdalena', title: 'El Magdalena', kuisi: 'el-magdalena' },
  { slug: 'la-hormiga-tras-tras', title: 'La Hormiga Tras Tras', kuisi: 'la-hormiga-tras-tras' },
  { slug: 'despues-de-esta-vida-que', title: '¿Después de esta vida qué?', kuisi: 'despues-de-esta-vida-que' },
  { slug: 'bajo-el-chorro-de-agua', title: 'Bajo el Chorro de Agua', kuisi: 'bajo-el-chorro-de-agua' },
  { slug: 'el-pensador', title: 'El Pensador', kuisi: 'el-pensador' },
  { slug: 'la-maya', title: 'La Maya', kuisi: 'la-maya' },
  { slug: 'la-culebra-macaurel', title: 'La Culebra Macaurel', kuisi: 'la-culebra-macaurel' },
  { slug: 'sabor-a-puya', title: 'Sabor a Puya', kuisi: 'sabor-a-puya' },
  { slug: 'aguacero-e-mayo', title: 'Aguacero e\' Mayo', kuisi: 'aguacero-e-mayo' },
  { slug: 'la-muerte', title: 'La Muerte', kuisi: 'la-muerte' },
  { slug: 'la-rebuscona', title: 'La Rebuscona', kuisi: 'la-rebuscona' },
  { slug: 'jaime-molina', title: 'Jaime Molina', kuisi: 'jaime-molina' },
  { slug: 'el-pondito', title: 'El Pondito', kuisi: 'el-pondito' },
  { slug: 'negrito-cabeza-e-cera', title: 'Negrito Cabeza É Cera', kuisi: 'negrito-cabeza-e-cera' },
  { slug: 'la-maestranza', title: 'La Maestranza', kuisi: 'la-maestranza' },
  { slug: 'la-icotea', title: 'La Icotea', kuisi: 'la-icotea' },
  { slug: 'el-fin-del-mundo', title: 'El Fin del Mundo', kuisi: 'el-fin-del-mundo' },
  { slug: 'el-nacimiento-de-felipe', title: 'El Nacimiento de Felipe', kuisi: 'el-nacimiento-de-felipe' },
  { slug: 'boza-y-media', title: 'Boza y Media', kuisi: 'boza-y-media' },
  { slug: 'muerto-borrachon', title: 'Muerto Borrachón', kuisi: 'muerto-borrachon' },
  { slug: 'invocacion', title: 'Invocación' },
  { slug: 'presagio', title: 'Presagio' },
  { slug: 'sin-camisa', title: 'Sin Camisa', kuisi: 'sin-camisa' },
  { slug: 'la-puya-de-damian', title: 'La Puya de Damián', kuisi: 'la-puya-de-damian' },
  { slug: 'indio-faroto', title: 'Indio Faroto', kuisi: 'indio-faroto' },
  { slug: 'la-acabacion', title: 'La Acabación', kuisi: 'la-acabacion' },
  { slug: 'porro-malangaleno', title: 'Porro Malangaleño' },
  { slug: 'conmigo-nadie-se-meta', title: 'Conmigo Nadie se Meta', kuisi: 'conmigo-nadie-se-meta' },
  { slug: 'colombia-sin-panama', title: 'Colombia sin Panamá', kuisi: 'colombia-sin-panama' },
  { slug: 'contigo-me-voy-mi-negra', title: 'Contigo Me Voy Mi Negra', kuisi: 'contigo-me-voy-mi-negra' },
  { slug: 'la-verdolaga', title: 'La Verdolaga', kuisi: 'la-verdolaga' },
  { slug: 'a-rro-rro', title: 'A Rro Rró', kuisi: 'a-rro-rro' },
  { slug: 'el-agua-se-va-acaba', title: 'El Agua Se Va Acaba\'', kuisi: 'el-agua-se-va-a-acabar' },
  { slug: 'el-mundo-al-reves', title: 'El Mundo al Revés', kuisi: 'el-mundo-al-reves' },
  { slug: 'la-guanabana-dulce', title: 'La Guanábana Dulce', kuisi: 'la-guanabana-dulce' },
  { slug: 'si-se-quema-el-monte', title: 'Si Se Quema el Monte', kuisi: 'si-se-quema-el-monte' },
  { slug: 'la-pasionaria', title: 'La Pasionaria', kuisi: 'la-pasionaria' },
  { slug: 'no-me-llores-muerto', title: 'No me llores muerto', kuisi: 'no-me-llores-muerto' },
];

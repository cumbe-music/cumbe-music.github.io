// Canciones de la sección "Música", en el orden en que aparecen.
// youtube: el código del video (lo que va después de "v=" en el enlace).
// Una canción sin código no se muestra; si ninguna lo tiene, la sección y su enlace del menú desaparecen.
export interface Song {
  title: string;
  author: string;
  rhythm: string;
  duration: string; // m:ss
  cover: string; // portada con título (la usa Google)
  scene: string; // el dibujo sin título, para los paneles; existe en -900.webp y -1600.webp
  youtube: string;
}

const allSongs: Song[] = [
  {
    title: 'Colombia sin Panamá',
    author: 'Camilo Rodríguez «Niño Lento»',
    rhythm: 'Bullerengue sentao',
    duration: '4:22',
    cover: '/images/music/colombia-sin-panama.webp',
    scene: '/images/music/colombia-sin-panama-limpio-escena',
    youtube: 'ot5P3TAkHlg',
  },
  {
    title: 'Currura',
    author: 'Toño Fernández',
    rhythm: 'Cumbia',
    duration: '5:36',
    cover: '/images/music/currura.webp',
    scene: '/images/music/currura-escena',
    youtube: 'kW10eyTcMAo',
  },
  {
    title: 'La Morenita',
    author: 'Mañe Mendoza',
    rhythm: 'Porro',
    duration: '6:06',
    cover: '/images/music/la-morenita.webp',
    scene: '/images/music/la-morenita-escena',
    youtube: 'N4qHJx-a_LY',
  },
];

export const songs = allSongs.filter(s => s.youtube);

// Enlace al canal de YouTube de la banda; vacío = no se muestra.
export const youtubeChannel = 'https://www.youtube.com/@cumbe_music';

export const watchUrl = (id: string) => `https://www.youtube.com/watch?v=${id}`;

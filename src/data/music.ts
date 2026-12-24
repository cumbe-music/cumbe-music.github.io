// Canciones de la sección "Música", en el orden en que aparecen.
// youtube: el código del video (lo que va después de "v=" en el enlace).
// Una canción sin código no se muestra; si ninguna lo tiene, la sección y su enlace del menú desaparecen.
export interface Song {
  title: string;
  author: string;
  rhythm: string;
  duration: string; // m:ss
  cover: string;
  youtube: string;
}

const allSongs: Song[] = [
  {
    title: 'Colombia sin Panamá',
    author: 'Camilo Rodríguez «Niño Lento»',
    rhythm: 'Bullerengue sentao',
    duration: '4:21',
    cover: '/images/music/colombia-sin-panama.webp',
    youtube: '',
  },
  {
    title: 'Currura',
    author: 'Toño Fernández',
    rhythm: 'Cumbia',
    duration: '5:36',
    cover: '/images/music/currura.webp',
    youtube: '',
  },
  {
    title: 'La Morenita',
    author: 'Mañe Mendoza',
    rhythm: 'Porro',
    duration: '6:06',
    cover: '/images/music/la-morenita.webp',
    youtube: '',
  },
];

export const songs = allSongs.filter(s => s.youtube);

// Enlace al canal de YouTube de la banda; vacío = no se muestra.
export const youtubeChannel = '';

export const watchUrl = (id: string) => `https://www.youtube.com/watch?v=${id}`;

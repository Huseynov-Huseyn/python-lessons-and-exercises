# Python Threading — Qeydlər

Mənbə: [Real Python — An Intro to Threading in Python](https://realpython.com/intro-to-python-threading/).
Nümunə kodlar bu qovluqdakı `.py` fayllardadır.

## 1. Thread nədir

Thread proqramın ayrıca icra axınıdır. Standart CPython-da GIL səbəbindən threadlər eyni anda yox, növbə ilə işləyir
(Python 3.13-dən isteğe bağlı GIL-siz build var, amma standart quraşdırma hələ də GIL ilə gəlir).

Buna görə threading **gözləmə (I/O) işlərini** sürətləndirir: fayl, API, baza sorğusu. Ağır CPU hesablamaları üçün
`multiprocessing` lazımdır.

> Fayl: `Thread.py`. Üç iş paralel başlayır. Ümumi vaxt işlərin cəmi deyil, ən uzun işin vaxtı qədərdir.

## 2. `join()` və daemon thread

- `join()`: main thread digər thread bitənə qədər gözləyir.
- Daemon thread: main bitən kimi dərhal dayandırılır, işi yarımçıq qala bilər. Adi thread isə proqram çıxmazdan əvvəl
  gözlənilir.

> Fayl: `main.py`

## 3. ThreadPoolExecutor

Threadləri əl ilə yaradıb `join()` etmək əvəzinə `with` bloku ilə hovuz istifadə olunur. Blok bitəndə bütün threadlər
avtomatik gözlənilir.

Diqqət: `map()` thread daxilindəki xətanı gizlədə bilər. Xətanı görmək üçün `submit()` + `future.result()` daha
etibarlıdır. Threadlərin bitmə sırası proqnozlaşdırılmazdır.

> Fayl: `multithread.py`

## 4. Race condition

İki və ya daha çox thread **eyni paylaşılan məlumatı** eyni vaxtda dəyişəndə yaranır. Səbəb: bir əməliyyat əslində üç
addımdır (**oxu → dəyiş → yaz**) və thread bu addımların ortasında dəyişdirilə bilər. Nəticədə biri digərinin yazdığını
üstündən silir.

Əsas terminlər:

- **Shared data:** bir neçə thread-in əlçatdığı dəyişən.
- **Critical section:** paylaşılan məlumatı dəyişən kod hissəsi.
- **Atomic:** bölünməz əməliyyat.
- **Thread-safe:** eyni anda çağırılsa da düzgün işləyən kod.

Race condition həmişə görünmür. Bir dəfə düzgün işləməsi kodun təhlükəsiz olduğunu göstərmir.

## 5. Lock

`Lock` eyni anda yalnız **bir** thread-in critical section-a girməsinə icazə verir. Həmişə `with` ilə işlədilir ki,
xəta olsa belə buraxılsın. Lazımsız yerdə işlətmək proqramı yavaşladır.

> Fayl: `race_conditions/main.py`

## 6. Deadlock

Thread kilidi alıb buraxmasa və ya eyni kilidi ikinci dəfə almağa çalışsa, proqram əbədi asılı qalır.
Qoruyucu tədbirlər:

- `Lock`-u `with` ilə işlət.
- Eyni thread kilidi təkrar almalıdırsa, `RLock` istifadə et.

## 7. Producer-Consumer

Bir thread məlumat istehsal edir, digəri emal edir. Üç versiya var:

| Fayl                 | Yanaşma                                                  | Nəticə                                                              |
|----------------------|----------------------------------------------------------|---------------------------------------------------------------------|
| `prodcom_lock.py`    | İki `Lock`, tək elementlik pipeline                      | İşləyir, amma burst-ı udmur                                         |
| `prodcom_queue.py`   | `Queue` + `Event`                                        | Burst-ı udur, thread-safe. Nadir hallarda consumer asılı qala bilər |
| `prodcom_bestway.py` | `Queue` + `Event` + `timeout` + `task_done()` + `join()` | Ən etibarlı versiya                                                 |

Qayda: threadlər arasında məlumat ötürmək lazımdırsa, əvvəlcə `queue.Queue` düşün.

## 8. Semaphore, Timer, Barrier

| Alət           | Nə edir                                                                              |
|----------------|--------------------------------------------------------------------------------------|
| `Semaphore(N)` | Eyni anda ən çox N thread-ə icazə verir (məsələn, bağlantı hovuzunu məhdudlaşdırmaq) |
| `Timer`        | Funksiyanı X saniyədən sonra yeni thread-də çağırır, `cancel()` ilə ləğv olunur      |
| `Barrier(N)`   | N thread toplaşana qədər hamını gözlədir, sonra birdən buraxır                       |

> Fayl: `Threading_objects.py`

## Hansı halda nə işlətməli

| Vəziyyət                                                     | Alət                 |
|--------------------------------------------------------------|----------------------|
| Bir neçə müstəqil I/O işi (məsələn, müxtəlif bazalara sorğu) | `ThreadPoolExecutor` |
| Paylaşılan dəyişəni dəyişmək                                 | `Lock`               |
| Threadlər arasında məlumat ötürmək                           | `Queue`              |
| Threadə dayanma siqnalı vermək                               | `Event`              |
| Eyni anda ən çox N thread                                    | `Semaphore`          |
| Ağır CPU hesablaması                                         | `multiprocessing`    |

## Xülasə cədvəli

| Alət        | Sualı                                         | Nümunə                            |
|-------------|-----------------------------------------------|-----------------------------------|
| `Lock`      | "Eyni anda yalnız **1** thread"               | Paylaşılan dəyişəni yeniləmək     |
| `Semaphore` | "Eyni anda ən çox **N** thread"               | Bağlantı hovuzunu məhdudlaşdırmaq |
| `Event`     | "Bir thread siqnal verir, digərləri yoxlayır" | Dayandırma bayrağı                |
| `Queue`     | "Threadlər arasında məlumat ötürmək"          | Producer-Consumer                 |
| `Timer`     | "X saniyədən sonra bir iş gör"                | Xatırlatma, timeout               |
| `Barrier`   | "Hamı hazır olana qədər gözlə"                | Hazırlıqdan sonra birgə start     |

## Conclusion (Yekun)

- Thread-lər **növbə ilə** işləyir, sıra **proqnozlaşdırılmazdır**.
- Threading əsasən **gözləmə vaxtını** azaldır, CPU hesablamasını sürətləndirmir.
- Paylaşılan məlumat varsa, **race condition** riski var. Həll yolları: `Lock` və ya `Queue`.
- Ən təhlükəsiz yanaşma paylaşılan dəyişənlərdən mümkün qədər qaçmaqdır.
- Threadləri `ThreadPoolExecutor` ilə idarə et, kilidləri `with` ilə işlət, xətaları `future.result()` ilə yoxla.
- Gündəlik işdə ən çox istifadə olunacaq əsas model: `ThreadPoolExecutor`. Threadlər arasında məlumat axını lazım olanda
  `Queue` + `Event`.
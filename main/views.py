import time
import concurrent.futures
from django.db import connection
from django.shortcuts import render
from django.views import View
import pandas as pd
import plotly.express as px

from bokeh.plotting import figure
from bokeh.embed import components
from bokeh.models import ColumnDataSource, HoverTool
from bokeh.resources import CDN
from rest_framework import viewsets
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from .serializers import AircraftSerializer, AirportSerializer, BookingSerializer, EmployeeSerializer, FlightSerializer, FlightEmployeeSerializer, PassengerSerializer, TicketSerializer
from .repositories import AircraftRepository, AirportRepository, BookingRepository, EmployeeRepository, FlightEmployeeRepository, FlightRepository, PassengerRepository, TicketRepository


class FlightReportView(APIView): #викликаємо агрегований клас, який виводить к-ть бронювань на рейс
    permission_classes = [IsAuthenticated]
    def get(self, request):
        repo = FlightRepository()
        report = repo.get_flight_report()
        return Response(report)

class AircraftViewSet(viewsets.ModelViewSet):
    queryset = AircraftRepository().get_all()
    serializer_class = AircraftSerializer

class AirportViewSet(viewsets.ModelViewSet):
    queryset = AirportRepository().get_all()
    serializer_class = AirportSerializer

class BookingViewSet(viewsets.ModelViewSet):
    queryset = BookingRepository().get_all()
    serializer_class = BookingSerializer

class EmployeeViewSet(viewsets.ModelViewSet):
    queryset = EmployeeRepository().get_all()
    serializer_class = EmployeeSerializer

class FlightViewSet(viewsets.ModelViewSet):
    queryset = FlightRepository().get_all()
    serializer_class = FlightSerializer

class FlightEmployeeViewSet(viewsets.ModelViewSet):
    queryset = FlightEmployeeRepository().get_all()
    serializer_class = FlightEmployeeSerializer

class PassengerViewSet(viewsets.ModelViewSet):
    queryset = PassengerRepository().get_all()
    serializer_class = PassengerSerializer

class TicketViewSet(viewsets.ModelViewSet):
    queryset = TicketRepository().get_all()
    serializer_class = TicketSerializer

class PassengerBookingCountView(APIView):
    def get(self, request):
        repo = PassengerRepository()
        data = repo.get_passenger_avg_ticket_price()
        df = pd.DataFrame(list(data))
        return Response(df.to_dict(orient='records'))

class BookingStatusStatsView(APIView):
    def get(self, request):
        repo = BookingRepository()
        data = repo.get_booking_status_stats()
        df = pd.DataFrame(list(data))
        return Response(df.to_dict(orient='records'))

class AircraftAvgBookingsView(APIView):
    def get(self, request):
        repo = AircraftRepository()
        data = repo.get_aircraft_avg_capacity_by_manufacturer()
        df = pd.DataFrame(list(data))
        return Response(df.to_dict(orient='records'))

class AirportFlightCountView(APIView):
    def get(self, request):
        repo = AirportRepository()
        data = repo.get_airport_flight_count()
        df = pd.DataFrame(list(data))
        return Response(df.to_dict(orient='records'))

class EmployeeFlightCountView(APIView):
    def get(self, request):
        repo = EmployeeRepository()
        data = repo.get_employee_flight_count()
        df = pd.DataFrame(list(data))
        return Response(df.to_dict(orient='records'))

class TicketClassAvgPriceView(APIView):
    def get(self, request):
        repo = TicketRepository()
        data = repo.get_ticket_class_avg_price()
        df = pd.DataFrame(list(data))
        return Response(df.to_dict(orient='records'))

class TicketStatsView(APIView):
    def get(self, request):
        repo = TicketRepository()
        data = repo.get_all()
        df = pd.DataFrame(list(data.values()))

        # пункт 2.a: Основні статистичні показники
        stats = {
            'mean': df['price'].mean(),
            'median': df['price'].median(),
            'min': df['price'].min(),
            'max': df['price'].max()
        }
        # пункт 2.b: Групування та агрегація
        grouped = df.groupby('ticket_class')['price'].mean().reset_index()

        return Response({
            'stats': stats,
            'grouped_by_class': grouped.to_dict(orient='records')
        })


class DashboardView(View):
    def get(self, request):
        plotly_graphs = []
        bokeh_components = []
        bokeh_resources = CDN.render()

        # --- ФІЛЬТРАЦІЯ (Завдання 3.c) ---
        # Отримуємо значення з форми (якщо воно є). Якщо немає - ставимо 0.
        min_price_filter = request.GET.get('min_price', 0)
        try:
            min_price_filter = float(min_price_filter)
        except ValueError:
            min_price_filter = 0

        # ---------------------------------------------------------
        # 1. ПАСАЖИРИ: Середня ціна
        # ---------------------------------------------------------
        repo1 = PassengerRepository()
        df1 = pd.DataFrame(list(repo1.get_passenger_avg_ticket_price()))

        if not df1.empty:
            df1['avg_price'] = df1['avg_price'].fillna(0).astype(float)
            df1['full_name'] = df1['first_name'] + " " + df1['last_name']

            # Групуємо
            df1_clean = df1.groupby('full_name', as_index=False)['avg_price'].mean()

            # --- ЗАСТОСОВУЄМО ФІЛЬТР ---
            # Залишаємо тільки тих, у кого ціна вища за введену
            df1_clean = df1_clean[df1_clean['avg_price'] >= min_price_filter]

            df1_clean = df1_clean.sort_values(by='avg_price', ascending=False)

            # Plotly
            fig1 = px.bar(df1_clean, x='full_name', y='avg_price',
                          title=f"Plotly: Середня ціна (Фільтр: > {min_price_filter}$)")
            plotly_graphs.append(fig1.to_html(full_html=False, include_plotlyjs='cdn'))

            # Bokeh
            source1 = ColumnDataSource(df1_clean)
            p1 = figure(x_range=df1_clean['full_name'].tolist(), height=350,
                        title=f"Bokeh: Середня ціна (> {min_price_filter}$)", tools="")
            p1.vbar(x='full_name', top='avg_price', width=0.9, source=source1,
                    line_color='white', fill_color="#718dbf")
            p1.add_tools(HoverTool(tooltips=[("Пасажир", "@full_name"), ("Ціна", "$@avg_price{0.00}")]))
            bokeh_components.append(components(p1))

        # ---------------------------------------------------------
        # 2. БРОНЮВАННЯ: Статуси
        # ---------------------------------------------------------
        repo2 = BookingRepository()
        df2 = pd.DataFrame(list(repo2.get_booking_status_stats()))

        if not df2.empty:
            df2['status'] = df2['status'].fillna('Unknown').astype(str)

            # Plotly
            fig2 = px.pie(df2, names='status', values='count', title="Plotly: Статуси бронювань")
            plotly_graphs.append(fig2.to_html(full_html=False, include_plotlyjs='cdn'))

            # Bokeh
            source2 = ColumnDataSource(df2)
            p2 = figure(x_range=df2['status'].tolist(), height=350, title="Bokeh: Статуси бронювань")
            p2.vbar(x='status', top='count', width=0.9, source=source2, color="mediumseagreen")
            p2.add_tools(HoverTool(tooltips=[("Статус", "@status"), ("Кількість", "@count")]))
            bokeh_components.append(components(p2))

        # ---------------------------------------------------------
        # 3. ЛІТАКИ: Місткість
        # ---------------------------------------------------------
        repo3 = AircraftRepository()
        df3 = pd.DataFrame(list(repo3.get_aircraft_avg_capacity_by_manufacturer()))

        if not df3.empty:
            df3['avg_capacity'] = df3['avg_capacity'].fillna(0).astype(float)
            df3['manufacturer'] = df3['manufacturer'].fillna('Unknown').astype(str)

            # Групуємо по виробнику
            df3_clean = df3.groupby('manufacturer', as_index=False)['avg_capacity'].mean()

            # Plotly
            fig3 = px.bar(df3_clean, x='manufacturer', y='avg_capacity', title="Plotly: Місткість літаків")
            plotly_graphs.append(fig3.to_html(full_html=False, include_plotlyjs='cdn'))

            # Bokeh
            source3 = ColumnDataSource(df3_clean)
            p3 = figure(x_range=df3_clean['manufacturer'].tolist(), height=350, title="Bokeh: Місткість літаків")
            p3.vbar(x='manufacturer', top='avg_capacity', width=0.5, source=source3, color="orange")
            bokeh_components.append(components(p3))

        # ---------------------------------------------------------
        # 4. АЕРОПОРТИ: Рейси
        # ---------------------------------------------------------
        repo4 = AirportRepository()
        df4 = pd.DataFrame(list(repo4.get_airport_flight_count()))

        if not df4.empty:
            df4['flight_count'] = df4['flight_count'].fillna(0).astype(int)
            df4['name'] = df4['name'].fillna('Unknown').astype(str)

            # Групуємо (щоб назви були унікальними)
            df4_clean = df4.groupby('name', as_index=False)['flight_count'].sum()
            df4_clean = df4_clean.sort_values(by='flight_count', ascending=False)

            # Plotly
            fig4 = px.scatter(df4_clean, x='name', y='flight_count', title="Plotly: Рейси з аеропортів")
            plotly_graphs.append(fig4.to_html(full_html=False, include_plotlyjs='cdn'))

            # Bokeh
            source4 = ColumnDataSource(df4_clean)
            p4 = figure(x_range=df4_clean['name'].tolist(), height=350, title="Bokeh: Рейси з аеропортів")
            p4.circle(x='name', y='flight_count', size=15, source=source4, color="crimson")
            p4.add_tools(HoverTool(tooltips=[("Аеропорт", "@name"), ("Рейсів", "@flight_count")]))
            bokeh_components.append(components(p4))

        # ---------------------------------------------------------
        # 5. ПРАЦІВНИКИ: Рейси
        # ---------------------------------------------------------
        repo5 = EmployeeRepository()
        try:
            df5 = pd.DataFrame(list(repo5.get_employee_flight_count()))
        except Exception:
            df5 = pd.DataFrame()

        if not df5.empty:
            df5['flight_count'] = df5['flight_count'].fillna(0).astype(int)
            # Чисте ім'я без ID
            df5['full_name'] = df5['first_name'] + " " + df5['last_name']

            # Агрегація: сумуємо рейси для людей з однаковими іменами
            df5_clean = df5.groupby('full_name', as_index=False)['flight_count'].sum()
            df5_clean = df5_clean.sort_values(by='flight_count', ascending=False)

            # Plotly
            fig5 = px.bar(df5_clean, x='full_name', y='flight_count', title="Plotly: Рейси працівників")
            plotly_graphs.append(fig5.to_html(full_html=False, include_plotlyjs='cdn'))

            # Bokeh
            source5 = ColumnDataSource(df5_clean)
            p5 = figure(x_range=df5_clean['full_name'].tolist(), height=350, title="Bokeh: Рейси працівників")
            p5.vbar(x='full_name', top='flight_count', width=0.9, source=source5, color="purple")
            p5.add_tools(HoverTool(tooltips=[("Працівник", "@full_name"), ("Рейсів", "@flight_count")]))
            bokeh_components.append(components(p5))

        # ---------------------------------------------------------
        # 6. КВИТКИ: Ціна по класах
        # ---------------------------------------------------------
        repo6 = TicketRepository()
        df6 = pd.DataFrame(list(repo6.get_ticket_class_avg_price()))

        if not df6.empty:
            df6['avg_price'] = df6['avg_price'].fillna(0).astype(float)
            df6['ticket_class'] = df6['ticket_class'].fillna('Unknown').astype(str)

            # Plotly
            fig6 = px.bar(df6, x='ticket_class', y='avg_price', title="Plotly: Ціна по класах")
            plotly_graphs.append(fig6.to_html(full_html=False, include_plotlyjs='cdn'))

            # Bokeh
            source6 = ColumnDataSource(df6)
            p6 = figure(x_range=df6['ticket_class'].tolist(), height=350, title="Bokeh: Ціна по класах")
            p6.vbar(x='ticket_class', top='avg_price', width=0.9, source=source6, color="navy")
            p6.add_tools(HoverTool(tooltips=[("Клас", "@ticket_class"), ("Середня ціна", "$@avg_price{0.00}")]))
            bokeh_components.append(components(p6))

        context = {
            'plotly_graphs': plotly_graphs,
            'bokeh_data': bokeh_components,
            'bokeh_resources': bokeh_resources,
            'current_min_price': min_price_filter,  # Додали це
        }
        return render(request, 'analytics/dashboard.html', context)


class PerformanceView(View):
    def get(self, request):
        # --- НАЛАШТУВАННЯ ЕКСПЕРИМЕНТУ ---
        TOTAL_REQUESTS = 200  # Кількість запитів (як в умові)
        thread_counts = [1, 2, 4, 8, 16, 32]  # Варіанти кількості потоків
        results = []

        # Функція, яка імітує один запит до БД
        # Ми просто беремо count(), це легкий запит, але ми їх зробимо багато
        def heavy_db_query():
            from .models import Flight  # Імпорт всередині, щоб не було помилок
            # Робимо запит. connection.close() потрібен, щоб Django не сварився на потоки
            count = Flight.objects.count()
            connection.close()
            return count

        print("--- Починаємо тест продуктивності ---")

        # --- ЗАПУСК ЕКСПЕРИМЕНТУ ---
        for workers in thread_counts:
            start_time = time.time()

            # concurrent.futures.ThreadPoolExecutor - це і є багатопотоковість
            with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as executor:
                # Запускаємо функцію heavy_db_query 'TOTAL_REQUESTS' разів
                list(executor.map(lambda _: heavy_db_query(), range(TOTAL_REQUESTS)))

            end_time = time.time()
            duration = end_time - start_time

            print(f"Потоків: {workers}, Час: {duration:.4f} сек")
            results.append({'workers': workers, 'time': duration})

        # --- ВІЗУАЛІЗАЦІЯ (Plotly) ---
        df_perf = pd.DataFrame(results)

        # Лінійний графік: Залежність часу від кількості потоків
        fig = px.line(
            df_perf,
            x='workers',
            y='time',
            title=f'Залежність часу виконання ({TOTAL_REQUESTS} запитів) від к-сті потоків',
            markers=True,
            labels={'workers': 'Кількість потоків', 'time': 'Час виконання (сек)'}
        )
        graph_html = fig.to_html(full_html=False, include_plotlyjs='cdn')

        # Визначаємо найкращий результат
        best_result = df_perf.loc[df_perf['time'].idxmin()]

        context = {
            'performance_graph': graph_html,
            'best_workers': int(best_result['workers']),
            'best_time': round(best_result['time'], 3),
            'total_requests': TOTAL_REQUESTS
        }
        return render(request, 'analytics/performance.html', context)
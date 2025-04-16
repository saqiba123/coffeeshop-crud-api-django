from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, permissions
from .models import Order
from .serializers import OrderSerializer
from rest_framework.generics import get_object_or_404
from drf_spectacular.utils import extend_schema

#>>>>>>> OrderListCreateView
class OrderListCreateView(APIView):
    serializer_class = OrderSerializer
    # get all the orders
    @extend_schema(
        operation_id="list_orders",
        responses=OrderSerializer(many=True)
    )
    def get(self, request):
        orders = Order.objects.all().order_by('-created_at')
        serializer = OrderSerializer(orders, many=True)
        return Response(serializer.data)

    # create order
    @extend_schema(
        operation_id="create_order",
        request=OrderSerializer,
        responses=OrderSerializer
    )
    def post(self, request):
        serializer = OrderSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(user=request.user)  # attach the user
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class OrderDetailView(APIView):
    serializer_class = OrderSerializer
    
    # Get a particular order
    @extend_schema(
        operation_id="retrieve_order",
        responses=OrderSerializer
    )
    def get(self, request, pk):
        order = get_object_or_404(Order, pk=pk, user=request.user)
        serializer = OrderSerializer(order)
        return Response(serializer.data)

    # update the order
    def put(self, request, pk):
        order = get_object_or_404(Order, pk=pk, user=request.user)
        serializer = OrderSerializer(order, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    # delete the order
    def delete(self, request, pk):
        order = get_object_or_404(Order, pk=pk, user=request.user)
        order.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

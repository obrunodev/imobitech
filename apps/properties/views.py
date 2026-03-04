from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpRequest, HttpResponse
from django.contrib.auth.decorators import user_passes_test
from django.contrib import messages
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import UserPassesTestMixin
from django.db.models import Q
from .models import Property, PropertyImage
from .forms import PropertyForm, PropertyImageFormSet


def is_superuser(user):
    return user.is_superuser


class PropertyListView(ListView):
    model = Property
    template_name = 'properties/lista.html'
    context_object_name = 'properties'
    paginate_by = 12

    def get_queryset(self):
        queryset = Property.objects.filter(is_active=True).select_related('created_by').prefetch_related('images')
        
        # Search functionality
        search_query = self.request.GET.get('search')
        if search_query:
            queryset = queryset.filter(
                Q(title__icontains=search_query) |
                Q(description__icontains=search_query) |
                Q(neighborhood__icontains=search_query) |
                Q(city__icontains=search_query)
            )
        
        # Filter by property type
        property_type = self.request.GET.get('tipo')
        if property_type:
            queryset = queryset.filter(property_type=property_type)
        
        # Filter by neighborhood
        neighborhood = self.request.GET.get('bairro')
        if neighborhood:
            queryset = queryset.filter(neighborhood__icontains=neighborhood)
        
        # Filter by price range
        price_min = self.request.GET.get('preco_min')
        price_max = self.request.GET.get('preco_max')
        if price_min:
            queryset = queryset.filter(price__gte=price_min)
        if price_max:
            queryset = queryset.filter(price__lte=price_max)
        
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['total_imoveis'] = self.get_queryset().count()
        context['search_query'] = self.request.GET.get('search', '')
        context['selected_tipo'] = self.request.GET.get('tipo', '')
        context['selected_bairro'] = self.request.GET.get('bairro', '')
        context['selected_preco_min'] = self.request.GET.get('preco_min', '')
        context['selected_preco_max'] = self.request.GET.get('preco_max', '')
        return context


class PropertyDetailView(DetailView):
    model = Property
    template_name = 'properties/detail.html'
    context_object_name = 'property'
    slug_url_kwarg = 'slug'

    def get_queryset(self):
        return Property.objects.filter(is_active=True).prefetch_related('images')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['images'] = self.object.images.all()
        context['primary_image'] = self.object.get_primary_image()
        return context


class PropertyCreateView(UserPassesTestMixin, CreateView):
    model = Property
    form_class = PropertyForm
    template_name = 'properties/form.html'
    success_url = reverse_lazy('properties:list')

    def test_func(self):
        return self.request.user.is_superuser

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if self.request.POST:
            context['image_formset'] = PropertyImageFormSet(self.request.POST, self.request.FILES)
        else:
            context['image_formset'] = PropertyImageFormSet()
        return context

    def form_valid(self, form):
        context = self.get_context_data()
        image_formset = context['image_formset']
        
        form.instance.created_by = self.request.user
        
        if image_formset.is_valid():
            self.object = form.save()
            image_formset.instance = self.object
            image_formset.save()
            messages.success(self.request, 'Property created successfully!')
            return super().form_valid(form)
        else:
            return self.form_invalid(form)

    def handle_no_permission(self):
        messages.error(self.request, 'You do not have permission to access this page.')
        return redirect('properties:list')


class PropertyUpdateView(UserPassesTestMixin, UpdateView):
    model = Property
    form_class = PropertyForm
    template_name = 'properties/form.html'
    slug_url_kwarg = 'slug'

    def test_func(self):
        return self.request.user.is_superuser

    def get_success_url(self):
        return reverse_lazy('properties:detail', kwargs={'slug': self.object.slug})

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if self.request.POST:
            context['image_formset'] = PropertyImageFormSet(
                self.request.POST, self.request.FILES, instance=self.object
            )
        else:
            context['image_formset'] = PropertyImageFormSet(instance=self.object)
        return context

    def form_valid(self, form):
        context = self.get_context_data()
        image_formset = context['image_formset']
        
        if image_formset.is_valid():
            self.object = form.save()
            image_formset.instance = self.object
            image_formset.save()
            messages.success(self.request, 'Property updated successfully!')
            return super().form_valid(form)
        else:
            return self.form_invalid(form)

    def handle_no_permission(self):
        messages.error(self.request, 'You do not have permission to access this page.')
        return redirect('properties:list')


class PropertyDeleteView(UserPassesTestMixin, DeleteView):
    model = Property
    template_name = 'properties/confirm_delete.html'
    slug_url_kwarg = 'slug'
    success_url = reverse_lazy('properties:list')

    def test_func(self):
        return self.request.user.is_superuser

    def delete(self, request, *args, **kwargs):
        messages.success(request, 'Property deleted successfully!')
        return super().delete(request, *args, **kwargs)

    def handle_no_permission(self):
        messages.error(self.request, 'You do not have permission to access this page.')
        return redirect('properties:list')


# HTMX view for property details modal
@user_passes_test(is_superuser)
def property_detail_modal(request, pk):
    property = get_object_or_404(Property, pk=pk)
    images = property.images.all()
    primary_image = property.get_primary_image()
    
    return render(request, 'properties/detail_modal.html', {
        'property': property,
        'images': images,
        'primary_image': primary_image
    })

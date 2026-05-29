from django.db import models
from django.urls import reverse

class Space(models.Model):
    """Model representing a spaces in  witch locate clients."""
    #name = models.CharField(max_length=200, help_text='4.1B01')

    name = models.CharField(
        max_length=200,
        unique=True,
        help_text='4.1B01'
    )

    description = models.TextField(
        blank=True,
        null=True,
        verbose_name='Descripción'
    )

    location = models.CharField(
        max_length=200,
        blank=True,
        null=True,
        verbose_name='Ubicación',
        help_text='Edificio, planta, aula o laboratorio'
    )

    is_active = models.BooleanField(
        default=True,
        verbose_name='Activo'
    )
       
    class Meta:
        ordering = ['name']

    def __str__(self):
        """String for representing the Model object."""
        return self.name
 
    def get_absolute_url(self):
        """Returns the url to access a particular space."""
        return reverse('space-detail', args=[str(self.id)])


class Client(models.Model):
    """Model representing a clients to include in the colony."""  
    name = models.CharField(max_length=200, help_text='it001')
    
    domain = models.CharField(max_length=200, help_text='lab.it.uc3m.es')

    description = models.TextField(
        blank=True,
        null=True,
        verbose_name='Descripción'
    )

    inventory_number = models.CharField(
        max_length=100,
        blank=True,
        null=True,
        verbose_name='Número de inventario',
        help_text='Número de inventario del equipo'
    )
    
    #space = models.ForeignKey(Space, on_delete=models.SET_NULL, null=True)
    space = models.ForeignKey(
        Space,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='clients'
    )

    registration_date = models.DateField(
       null=True,
       blank=True,
       verbose_name='Fecha de alta',
       help_text='Fecha de alta del equipo'
    )
  
    class Meta:
        ordering = ['name', 'domain']
        
    def __str__(self):
        """String for representing the Model object."""
        return f'{self.name}.{self.domain}'   
    
    def get_absolute_url(self):
        """Returns the url to access a particular client."""
        return reverse('clients-detail', args=[str(self.id)])

  
class NetAddress(models.Model):    
    """Model representing a network address of a client."""
    
    #client = models.ForeignKey(Client, on_delete=models.SET_NULL, null=True, blank=True)
   
    client = models.ForeignKey(
        Client,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='addresses'
    )
    
    #NET_TYPE_ADDR = (
    #    ('IPv4', 'IPv4'),
    #    ('IPv6', 'IPv6'),
    #)
    
    #ip_add = models.GenericIPAddressField(protocol=NET_TYPE_ADDR)
    ip_add = models.GenericIPAddressField()
    
    class Meta:
        ordering = ['ip_add']
    
    def __str__(self):
        """String for representing the Model object."""
        return self.ip_add
    
    def get_absolute_url(self):
        """Returns the url to access a particular NetAddress."""
        return reverse('netaddress-detail', args=[str(self.id)])
